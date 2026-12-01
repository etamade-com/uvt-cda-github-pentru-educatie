# Pentru formator – pregătire și desfășurare

## Înainte de atelier

1. Creați un repository gol și public, `uvt-cda-github-pentru-educatie`, în organizația `etamade-com`. Copiați conținutul directorului dezarhivat `uvt-cda-github-pentru-educatie` în el (nu directorul exterior). Activați Settings → General → Template repository.
2. În Settings → General → Features, activați Issues dacă doriți discuții ulterioare. Nu acordați tuturor participanților drept de editare asupra repository-ului original.
3. Verificați dreptul de a publica prezentarea, inclusiv notele de prezentator, care sunt accesibile în sursa Markdown. Stabiliți o licență potrivită materialelor originale; de exemplu, CC BY 4.0 dacă doriți să permiteți reutilizarea și adaptarea cu atribuire. Arhiva nu atribuie automat o licență în numele autorului.
4. Configurați Pages: Settings → Pages → Deploy from a branch → `main` → `/docs` → Save. Verificați site-ul înainte de atelier. Păstrați un exemplu deja publicat pentru demonstrație, la `/seminar/`, și testați `/prezentare/` pe proiector. `.nojekyll` permite publicarea statică a fișierelor.
5. Testați traseul **Use this template**, într-un repository separat, apoi ștergeți sau arhivați copia de test dacă nu vă mai trebuie. Efectuați un commit, un PR și un merge. Verificați accesul la pagină și afișarea fișierelor.
6. Distribuiți linkul repository-ului original și invitați participanții să își creeze/verifice contul GitHub înainte de atelier, dacă pot. Nu condiționați participarea de activarea GitHub Education sau Copilot.

## Agenda flexibilă (150 de minute)

| Interval | Activitate | Obiectiv |
| --- | --- | --- |
| 10:15–10:45 | Introducere, istoria Git, DPPD, Education și AI | Context și motivație |
| 10:45–11:00 | Cont și copie din șablon | Fiecare intră în propriul proiect |
| 11:00–11:20 | Exercițiul 1 | Markdown, commit și istoric |
| 11:20–11:45 | Exercițiul 2 | Branch, PR, feedback, merge |
| 11:45–11:50 | Pauză | Recuperăm ritmul |
| 11:50–12:05 | Bonus PDF–Markdown–AI | Conversie și verificare; opțional |
| 12:05–12:25 | GitHub Pages + prezentarea HTML | Demonstrație: ghidul seminarului și sursa Markdown a slide-urilor |
| 12:25–12:35 | Rezervă / mini-proiect cu AI / întrebări | Recuperăm pașii rămași |
| 12:35–12:45 | Proiecte pentru acasă și concluzii | Transfer în activitatea didactică |

**Notă:** prezentarea HTML are 42 de slide-uri și urmărește această agendă. Slide-urile 29–30 dezvăluie tehnica de construire și versionare a prezentărilor web. Pentru un ritm bun, folosiți Cuprins pentru a sări peste exemple opționale. Anexele 41–42 sunt pentru aprofundare.

## Ritmul pentru minimum 12 participanți

Lucrați în minimum șase perechi. Fiecare își păstrează contul propriu; colegii se ajută și își explică pașii. După exercițiul 1, verificați rapid dacă majoritatea a găsit istoricul. Dacă nu, demonstrați din nou, fără a trece la activitățile opționale. Pentru feedback, un comentariu verbal bine formulat este preferabil unei întârzieri provocate de configurarea accesului la un proiect privat.

## Dacă timpul devine insuficient

- La 11:20, dacă încă se creează conturi: treceți la o demonstrație a PR-ului în proiectul formatorului; participanții continuă ulterior.
- La 11:45: prioritizați înțelegerea commit-ului și a PR-ului. Nu este necesar ca toți să fi făcut merge.
- La 12:05: arătați un site deja publicat dacă Pages întârzie. Nu așteptați în grup după fiecare publicare.
- La 12:35: treceți obligatoriu la proiecte, recapitulare și întrebări.

Dacă nu funcționează internetul, deschideți fișa Markdown într-un editor local, comparați oral două variante și folosiți exportul HTML offline sau serverul local indicat în README. Regenerați exportul după schimbările sursei prin `python3 tools/export-offline.py`. Dacă accesul la AI lipsește, exemplul se poate discuta fără apel AI.

## Demonstrația prezentării HTML (în intervalul Pages)

1. Porniți prezentarea din browser. Folosiți **F** pentru ecran complet, **N** pentru note și **O** pentru cuprins. Notele apar într-un dialog; opțiunea **Deschide notele într-o fereastră separată** permite mutarea lor pe al doilea monitor. Fereastra se sincronizează cu slide-ul curent. Dacă browserul blochează ferestrele pop-up, utilizați dialogul.
2. La slide-ul 29, apăsați **Sursă**; modificați temporar o propoziție, apoi **Previzualizează**. Arătați că nu s-a modificat repository-ul.
3. Într-un proiect de test, deschideți `docs/prezentare/slide-uri.md` în GitHub și salvați un commit. Arătați istoricul. După publicare, reîncărcați site-ul. Nu promiteți actualizare instantanee.
4. Dacă nu avem timp, lăsați [proiectul P5](../04-proiecte-acasa/p5-prezentare-html.md) pentru acasă.

## Comenzi opționale de publicare (pentru formator, nu participanți)

După dezarhivare, intrați în directorul `uvt-cda-github-pentru-educatie`. Cu Git și GitHub CLI deja instalate și autentificate, puteți crea un repository nou prin:

```bash
git init -b main
git add .
git commit -m "Materiale atelier CDA 2026"
gh repo create etamade-com/uvt-cda-github-pentru-educatie --public --source=. --remote=origin --push
```

Dacă repository-ul există deja, nu executați comanda de creare; adaptați publicarea la proiectul existent. Pentru varianta grafică, folosiți New repository → upload files. Activați opțiunea Template repository după publicare.

[Înapoi la început](../README.md)
