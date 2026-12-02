#!/usr/bin/env python3
"""Aggregate GitHub Pages production and safe Markdown-only PR previews.

Only the trusted default branch is checked out/executed. PR files are data, fetched through GitHub's
contents API at an immutable SHA. Never publish PR HTML, JS, CSS or SVG.
"""
import argparse
import base64
from functools import lru_cache
import html
import json
import os
from pathlib import Path
import re
import shutil
import urllib.parse
import urllib.error
import urllib.request

if __package__:
    from . import discovery
else:
    import discovery

ROOT = Path(__file__).resolve().parents[1]
# Only these existing Markdown documents are rendered by the trusted site.
PREVIEW_FILES = (
    "docs/prezentare/slide-uri.md",
    "docs/prezentare/seminar-exemplu.md",
    "docs/seminar/ghid.md",
)
MARKER = "<!-- cda-pages-preview -->"
MAX_BYTES = 500_000
SHA = re.compile(r"[a-f0-9]{40}")
REPO = os.environ.get("GITHUB_REPOSITORY", "")
DEFAULT_BRANCH = os.environ.get("DEFAULT_BRANCH", "main")
API_URL = os.environ.get("GITHUB_API_URL", "https://api.github.com")
SERVER_URL = os.environ.get("GITHUB_SERVER_URL", "https://github.com")


def repository_context():
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", REPO):
        raise ValueError("GITHUB_REPOSITORY must identify owner/repository")
    return urllib.parse.quote(DEFAULT_BRANCH, safe="")


def api(path, method="GET", payload=None):
    request = urllib.request.Request(
        API_URL + path,
        data=None if payload is None else json.dumps(payload).encode(),
        headers={
            "Authorization": "Bearer " + os.environ["GH_TOKEN"],
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
            "User-Agent": "cda-pages-preview",
        },
        method=method,
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def pages(path):
    page = 1
    while True:
        batch = api(path + ("&" if "?" in path else "?") + f"per_page=100&page={page}")
        yield from batch
        if len(batch) < 100:
            return
        page += 1


def open_prs():
    return list(pages(f"/repos/{REPO}/pulls?state=open&base={repository_context()}"))


def internal_pr(pr):
    return (
        (pr.get("head", {}).get("repo") or {}).get("full_name", "").lower() == REPO.lower()
        and pr.get("base", {}).get("ref") == DEFAULT_BRANCH
    )


@lru_cache(maxsize=256)
def has_write_access(login):
    # Metadata: read is implicit for GITHUB_TOKEN. Association is not a role.
    if not login or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*", login):
        return False
    try:
        result = api(f"/repos/{REPO}/collaborators/{urllib.parse.quote(login, safe='')}/permission")
    except urllib.error.HTTPError as error:
        if error.code in (403, 404):
            return False
        raise
    # The endpoint's legacy permission value maps maintain to write.
    return result.get("permission") in {"write", "maintain", "admin"}


def authorized_event(event_name, event, actor, triggering_actor):
    if event_name in {"push", "workflow_dispatch"}:
        # The job-level guard accepts only the default branch. GitHub itself
        # requires write access for a push or manual dispatch in this repository.
        return True
    if event_name != "pull_request_target":
        return False
    pr = event.get("pull_request") or {}
    sender = (event.get("sender") or {}).get("login")
    if not internal_pr(pr):
        return False
    # On a re-run, require the original actor AND the user requesting the re-run.
    return all(has_write_access(login) for login in (sender, actor, triggering_actor))


def authorize():
    repository_context()
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as file:
        event = json.load(file)
    actor = os.environ.get("GITHUB_ACTOR", "")
    allowed = authorized_event(
        os.environ.get("GITHUB_EVENT_NAME"), event, actor,
        os.environ.get("GITHUB_TRIGGERING_ACTOR", actor),
    )
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
        print("authorized=" + str(allowed).lower(), file=out)
    if not allowed:
        print("Pages publication skipped: event not authorized.")


def eligible(pr):
    return (
        internal_pr(pr)
        and not pr.get("draft")
        and bool(SHA.fullmatch(pr.get("head", {}).get("sha") or ""))
        and has_write_access((pr.get("user") or {}).get("login"))
    )


def fetch_markdown(path, sha):
    # No checkout, build, imports, archive extraction, or execution from the PR.
    item = api(f"/repos/{REPO}/contents/{path}?ref={sha}")
    if item.get("type") != "file" or item.get("encoding") != "base64":
        raise ValueError(f"Not a regular Markdown file: {path}")
    if item.get("size", MAX_BYTES + 1) > MAX_BYTES:
        raise ValueError(f"Markdown file exceeds limit: {path}")
    data = base64.b64decode(item["content"])
    if len(data) > MAX_BYTES:
        raise ValueError(f"Markdown file exceeds limit: {path}")
    text = data.decode("utf-8")
    if "\x00" in text:
        raise ValueError("Binary content in Markdown")
    return text


def copy_production(destination):
    shutil.copytree(ROOT / "docs", destination)
    if (destination / "preview").exists():
        raise ValueError("docs/preview is reserved for generated PR previews")


def annotate_site(destination, number=None, sha=None):
    for path in destination.rglob("*.html"):
        source = path.read_text(encoding="utf-8")
        metadata = (
            f'<meta name="cda-repository" content="{html.escape(SERVER_URL + "/" + REPO, quote=True)}">'
            f'<meta name="cda-default-branch" content="{html.escape(DEFAULT_BRANCH, quote=True)}">'
        )
        if number is not None:
            metadata += (
                '<meta name="robots" content="noindex, nofollow, noarchive">'
                f'<meta name="cda-preview-ref" content="{sha}">'
                f'<meta name="cda-preview-number" content="{number}">'
            )
        source, count = re.subn(r"</head>", metadata + "</head>", source, count=1, flags=re.I)
        if count != 1:
            raise ValueError(f"Missing head: {path}")
        if number is not None:
            source = re.sub(r"<title>", f"<title>[Preview PR #{number}] ", source, count=1, flags=re.I)
        path.write_text(source, encoding="utf-8")


def build(output):
    if output.exists():
        raise ValueError("Output must not exist")
    repository_context()
    copy_production(output)
    discovery.render_production(output, REPO, DEFAULT_BRANCH, root=ROOT, server=SERVER_URL)
    annotate_site(output)
    manifest = []
    preview_root = output / "preview"
    preview_root.mkdir()
    for pr in open_prs():
        # Never publish or comment on an external contribution.
        if not internal_pr(pr):
            continue
        number = int(pr["number"])
        sha = pr["head"]["sha"]
        entry = {"number": number, "sha": sha, "status": "skipped"}
        manifest.append(entry)
        if not eligible(pr):
            continue
        target = preview_root / f"pr-{number}"
        try:
            # Copy only trusted default-branch assets; proposed Markdown is JSON-encoded
            # and consumed as text by the existing safe DOM renderer.
            shutil.copytree(ROOT / "docs", target)
            for path in PREVIEW_FILES:
                text = fetch_markdown(path, sha)
                destination = target / path.removeprefix("docs/")
                destination.unlink()
                destination.with_suffix(".json").write_text(
                    json.dumps(text, ensure_ascii=True), encoding="utf-8"
                )
            annotate_site(target, number, sha)
            entry["status"] = "published"
        except (ValueError, OSError, urllib.error.HTTPError) as error:
            shutil.rmtree(target, ignore_errors=True)
            entry["status"] = "unavailable"
            print(f"Preview PR #{number} unavailable: {type(error).__name__}")
    # Rebuilding from scratch automatically removes closed PR directories.
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as out:
        print("manifest=" + json.dumps(manifest, separators=(",", ":")), file=out)
    print(f"Prepared {sum(e['status'] == 'published' for e in manifest)} previews")


def upsert_comment(number, body, create=True):
    path = f"/repos/{REPO}/issues/{number}/comments"
    existing = next(
        (c for c in pages(path)
         if c["user"]["login"] == "github-actions[bot]" and MARKER in c["body"]),
        None,
    )
    if existing:
        if existing["body"] != body:
            api(f"/repos/{REPO}/issues/comments/{existing['id']}", "PATCH", {"body": body})
    elif create:
        api(path, "POST", {"body": body})


def notify():
    base = os.environ["PAGES_URL"].rstrip("/")
    manifest = json.loads(os.environ["PREVIEW_MANIFEST"])
    for entry in manifest:
        number = entry["number"]
        pr = api(f"/repos/{REPO}/pulls/{number}")
        if pr["state"] != "open" or pr["head"]["sha"] != entry["sha"]:
            continue  # Another event will rebuild from the latest state.
        if entry["status"] == "published":
            url = f"{base}/preview/pr-{number}/"
            body = (
                f"{MARKER}\n### Previzualizare disponibilă\n\n"
                f"- [Site-ul atelierului]({url})\n"
                f"- [Prezentarea]({url}prezentare/)\n"
                f"- [Prezentarea demonstrativă]({url}prezentare/seminar-exemplu.html)\n"
                f"- [Ghidul de seminar]({url}seminar/)\n\n"
                f"Versiune PR: \`{entry['sha'][:12]}\`. "
                "Sunt previzualizate textele Markdown, cu interfața aprobată din ramura implicită. "
                "Pagina este publică și va fi eliminată la închiderea PR-ului."
            )
        else:
            body = (
                f"{MARKER}\n### Previzualizare indisponibilă\n\n"
                "Previzualizarea este disponibilă pentru PR-uri fără statut de draft, "
                "din ramurile aceluiași repository, deschise de persoane cu drept de scriere, cu surse Markdown valide. "
                "Verificați jurnalul workflow-ului dacă PR-ul îndeplinește condițiile."
            )
        if not internal_pr(pr):
            continue
        upsert_comment(number, body, create=has_write_access((pr.get("user") or {}).get("login")))
    # Reconcile old comments too, including closed events coalesced by concurrency.
    for pr in pages(f"/repos/{REPO}/pulls?state=closed&base={repository_context()}"):
        if not internal_pr(pr):
            continue
        upsert_comment(
            pr["number"],
            MARKER + "\n### Previzualizare retrasă\n\nPR-ul a fost închis. "
            f"[Versiunea oficială]({base}/) rămâne disponibilă.",
            create=False,
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["authorize", "build", "notify"])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.command == "build":
        if args.output is None:
            parser.error("--output is required for build")
        build(args.output)
    elif args.command == "authorize":
        authorize()
    else:
        notify()
