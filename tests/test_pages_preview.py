"""Offline unit tests for authorization; no network, no real token."""
import unittest
from unittest.mock import patch
import urllib.error
from tools import pages_preview as preview


def pr(repo="example/materiale", branch="main", login="profesor", draft=False):
    return {
        "head": {"repo": {"full_name": repo}, "sha": "a" * 40},
        "base": {"ref": branch},
        "user": {"login": login},
        "draft": draft,
    }


class AuthorizationTests(unittest.TestCase):
    def setUp(self):
        self.repo = patch.object(preview, "REPO", "example/materiale")
        self.branch = patch.object(preview, "DEFAULT_BRANCH", "main")
        self.repo.start()
        self.branch.start()
        self.addCleanup(self.repo.stop)
        self.addCleanup(self.branch.stop)
        preview.has_write_access.cache_clear()
        self.addCleanup(preview.has_write_access.cache_clear)

    def test_external_pr_never_checks_permission(self):
        with patch.object(preview, "api") as api:
            external = pr(repo="visitor/materiale")
            self.assertFalse(preview.eligible(external))
            self.assertFalse(preview.authorized_event(
                "pull_request_target", {"pull_request": external, "sender": {"login": "visitor"}},
                "visitor", "visitor",
            ))
            api.assert_not_called()

    def test_internal_author_roles(self):
        for role, expected in (("read", False), ("triage", False), ("none", False),
                               ("write", True), ("maintain", True), ("admin", True)):
            with self.subTest(role=role), patch.object(preview, "api", return_value={"permission": role}):
                preview.has_write_access.cache_clear()
                self.assertEqual(preview.eligible(pr()), expected)

    def test_permission_lookup_denied(self):
        with patch.object(preview, "api", side_effect=urllib.error.HTTPError(
            "https://api.github.com", 403, "Forbidden", {}, None,
        )):
            self.assertFalse(preview.eligible(pr()))

    def test_draft_wrong_branch_deleted_fork(self):
        deleted = pr()
        deleted["head"]["repo"] = None
        with patch.object(preview, "api") as api:
            for candidate in (pr(draft=True), pr(branch="other"), deleted):
                self.assertFalse(preview.eligible(candidate))
            api.assert_not_called()

    def test_actor_and_rerun_permissions(self):
        event = {"pull_request": pr(), "sender": {"login": "profesor"}}
        with patch.object(preview, "has_write_access", side_effect=lambda login: login == "profesor"):
            self.assertTrue(preview.authorized_event("pull_request_target", event, "profesor", "profesor"))
            self.assertFalse(preview.authorized_event("pull_request_target", event, "profesor", "visitor"))
            self.assertFalse(preview.authorized_event("pull_request_target", event, "visitor", "profesor"))
            self.assertFalse(preview.authorized_event("pull_request_target", {}, "profesor", "profesor"))
            self.assertTrue(preview.authorized_event("push", {}, "profesor", "profesor"))

    def test_template_and_default_branch_are_dynamic(self):
        with patch.object(preview, "REPO", "teacher/my-course"), \
             patch.object(preview, "DEFAULT_BRANCH", "stable"), \
             patch.object(preview, "api", return_value={"permission": "write"}):
            self.assertTrue(preview.eligible(pr(repo="teacher/my-course", branch="stable")))


if __name__ == "__main__":
    unittest.main()
