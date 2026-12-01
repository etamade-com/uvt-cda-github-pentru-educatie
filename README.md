# GitHub pentru educație

**Atelier practic pentru cadrele didactice | Conferința CDA 2026 – Universitatea de Vest din Timișoara**

5 decembrie 2026 · 10:15–12:45 · Adrian Marinescu

Bine ați venit! Acesta este suportul de lucru al atelierului. Nu trebuie să știți să programați. Vom porni de la un material de seminar și vom vedea cum îl putem îmbunătăți, păstra în mai multe versiuni și discuta cu un coleg, fără să ne pierdem în fișiere numite „final”, „final 2” sau „final definitiv”.

## Începeți aici

| Pas | Ce facem | Timp orientativ |
| --- | --- | --- |
| [0. Pregătim spațiul de lucru](02-exercitii/00-pregatire.md) | Creăm propria copie a acestui proiect. | 15 min |
| [1. Modificăm o fișă didactică](02-exercitii/01-prima-modificare.md) | Învățăm Markdown, salvăm o modificare și vedem istoricul. | 20 min |
| [2. Revizuim un material împreună](02-exercitii/02-revizuire-colegiala.md) | Propunem o modificare, o discutăm și o integrăm. | 25 min |
| [Bonus: PDF → Markdown → AI](05-resurse/pdf-markdown-ai.md) | Pregătim o dată un text pentru a-l refolosi. | 15 min |
| [3. Publicăm o pagină web](02-exercitii/03-publicare-site.md) | Vedem cum transformăm un fișier Markdown într-un mic site. | 20 min, dacă timpul permite |
| [Demonstrație: prezentări HTML versionate](05-resurse/prezentari-html.md) | Vedem cum este construită și actualizată chiar prezentarea atelierului. | inclusă în demonstrația Pages |

**Prioritatea este să parcurgem pașii 0–2.** Restul poate fi continuat acasă, fără să pierdem firul atelierului. Nu este necesară aprobarea unui cont GitHub Education sau accesul la Copilot.

## Materiale și exemple

- [Repository-ul atelierului](https://github.com/etamade-com/uvt-cda-github-pentru-educatie) — ETAMADE.

- **[Deschideți prezentarea în browser](https://etamade-com.github.io/uvt-cda-github-pentru-educatie/prezentare/)** (adresă prevăzută după publicarea repository-ului original). Pentru copia proprie, folosiți adresa Pages a acesteia și adăugați `/prezentare/`.
- [Exemplu de prezentare pentru seminar (6 slide-uri)](https://etamade-com.github.io/uvt-cda-github-pentru-educatie/prezentare/seminar-exemplu.html) · [Sursa exemplului](docs/prezentare/seminar-exemplu.md).
- [Sursa Markdown a prezentării](docs/prezentare/slide-uri.md) · [Cum o modificăm?](05-resurse/prezentari-html.md).
- [Pagina principală a atelierului](https://etamade-com.github.io/uvt-cda-github-pentru-educatie/) (după publicare).
- [Fișă de seminar: evaluarea formativă](03-modele-didactice/fisa-seminar.md) — materialul pe care lucrăm împreună.
- [Model de proiect de lecție](03-modele-didactice/proiect-de-lectie.md) — exemplu fictiv de practică pedagogică.
- [Fișă de observare a lecției](03-modele-didactice/fisa-observare.md) — punct de plecare pentru discuții cu mentorul.
- [Jurnal reflexiv](03-modele-didactice/jurnal-reflexiv.md) — întrebări pentru autoevaluarea viitorului profesor.
- [Markdown pe scurt](05-resurse/markdown-pe-scurt.md) — un ghid la care puteți reveni oricând.

## După atelier

- [Proiecte pentru acasă](04-proiecte-acasa/README.md) — alegeți unul, potrivit disciplinei dumneavoastră.
- [GitHub Skills: exerciții oficiale](05-resurse/github-skills.md) — continuăm în ritm propriu.
- [GitHub Education și Copilot](05-resurse/github-education.md) — cum solicitați beneficiile academice.
- [Repere pedagogice și documentație](05-resurse/bibliografie.md).

## Înainte de a publica ceva

Acest repository conține **exemple fictive, concepute pentru atelier**, nu documente reale ale studenților sau elevilor. Nu adăugați note, prezențe, date personale, lucrări nepublicate ori materiale pentru care nu aveți drepturi. Un repository public și un site GitHub Pages sunt accesibile altor persoane. Pentru lucrul real cu date instituționale, urmați regulile universității și folosiți numai instrumentele autorizate.

## Publicare pe GitHub Pages

În **Settings → Pages → Build and deployment**, alegeți **Deploy from a branch**, ramura `main`, directorul `/docs`, apoi Save. Site-ul este static și conține deja toate fișierele necesare. Nu este necesară instalarea unui generator, compilarea sau un workflow GitHub Actions propriu. Dacă migrați de la versiunea cu generator extern, eliminați din repository fișierele vechi `.github/workflows/pages.yml`, `mkslides.yml`, `requirements.txt`, directorul `slides/`, `tools/build-site.py` și `tools/import-cda-logo.py` (numai dacă există și aparțin exclusiv acelei versiuni). Eliminați eventualele fișiere de build vechi din `site/`. Schimbați sursa de publicare din GitHub Actions în Deploy from a branch. Păstrați noul director `docs/` și fișierele didactice.

## Prezentare locală și offline

După dezarhivare, deschideți un terminal în directorul proiectului și rulați:

```bash
python3 -m http.server 8000 --directory docs
```

Deschideți `http://localhost:8000/` sau `http://localhost:8000/prezentare/`. Nu este necesară conexiunea la internet pentru afișare; linkurile externe și operațiunile GitHub necesită internet. Nu deschideți direct `docs/prezentare/index.html` prin dublu clic, deoarece browserul poate bloca citirea fișierului Markdown din sistemul local.

Pentru un singur fișier HTML care se deschide prin dublu clic, rulați `python3 tools/export-offline.py`. Exportul include slide-urile, stilurile, navigarea și siglele încorporate; este o fotografie a versiunii curente, pe care o puteți regenera. Dacă adăugați ulterior imagini externe sau fișiere media, folosiți serverul local pentru a le afișa și offline, dacă sunt salvate în proiect. Sursa unică rămâne `docs/prezentare/slide-uri.md`. Pentru exemplul de seminar, rulați `python3 tools/export-offline.py --demo seminar-offline.html`.

După publicare, site-ul are adresa Pages afișată în Settings → Pages. Dacă publicați sub alt utilizator sau nume, actualizați linkurile explicite de mai sus; site-ul deduce automat repository-ul la adresele standard `utilizator.github.io/nume-repository/`. Pentru un domeniu personalizat, modificați `fallbackRepository` în `docs/assets/site.js`.

## Identitate vizuală

Siglele ETAMADE și CDA–UVT sunt stocate local în `docs/assets/brand/`. Tema folosește fonturile de sistem, paleta neutră și simbolul sculptural ETAMADE, cu accente academice albastre și aurii. Nu se încarcă fonturi, sigle sau biblioteci JavaScript externe. Detalii în [credite](CREDITS.md).

GitHub Skills rămâne un traseu de aprofundare, iar exercițiile scurte sunt prioritare în sală.

[Programul conferinței CDA 2026](https://cda.uvt.ro/conferinta-cda-2026/) · [Indicații pentru formator](organizare/README.md)
