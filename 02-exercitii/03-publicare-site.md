# 3. Publicăm site-ul unui seminar

**20 de minute | opțional | demonstrație sau lucru individual**

Veți publica un ghid demonstrativ pentru studenți, fără funcții de catalog sau de administrare a activității din Moodle. Fișierul este deja pregătit în format Markdown. Nu este nevoie să scrieți cod HTML ori să instalați programe suplimentare.

## Pasul 1 — Personalizăm pagina

Deschideți [docs/seminar/ghid.md](../docs/seminar/ghid.md) în proiectul propriu, apoi selectați pictograma de editare. Modificați titlul și adăugați o cerință pentru un seminar pe care îl predați.

Salvați direct în `main`, cu mesajul `Adaptez ghidul seminarului`. Pagina HTML `docs/seminar/index.html` afișează automat conținutul fișierului Markdown printr-un script local, fără să modificați codul.

## Pasul 2 — Activăm GitHub Pages

Folosiți un repository public cu date fictive (în planul gratuit, publicarea dintr-un repository privat poate să nu fie disponibilă). Nu faceți public un repository privat care conține materiale reale sau date sensibile. În acel caz, urmăriți demonstrația formatorului sau folosiți un nou proiect public, exclusiv demonstrativ.

1. Deschideți **Settings → Pages** în proiectul propriu.
2. La **Build and deployment → Source**, selectați **GitHub Actions**.
3. În fila **Actions**, selectați **GitHub Pages — production and PR previews**, apoi **Run workflow** din ramura implicită (de regulă `main`). Dacă este necesar, verificați permisiunile mediului `github-pages` conform [ghidului de configurare](../organizare/pages-preview.md).
4. Așteptați publicarea. Dacă procesul durează, continuați celelalte activități. În fila **Actions** puteți urmări stadiul publicării. Adresa site-ului apare în **Settings → Pages**.
5. Deschideți adresa afișată. De regulă, va fi `https://UTILIZATOR.github.io/NUME-REPOSITORY/` (exemplu de structură, nu link funcțional). Din pagina principală, alegeți **Seminar demonstrativ** sau adăugați `/seminar/` la adresă.

**Înainte de publicare:** verificați cine are drept de scriere în proiect și limitați mediul `github-pages` la ramura implicită. Numai propunerile interne, trimise și actualizate de persoane autorizate, pot porni publicarea automată. Cititorii externi pot trimite sugestii din propriile copii, dar nu pot porni aceste sarcini. [Ghid de acces și colaborare](../05-resurse/acces-si-colaborare.md).

## Pasul 3 — Propunem o modificare fără a schimba site-ul oficial

1. Editați din nou `docs/seminar/ghid.md`, dar salvați modificarea într-o ramură nouă, de exemplu `revizuire-ghid`.
2. Deschideți un pull request către ramura implicită a aceluiași repository, fără statut de draft.
3. După publicarea reușită, consultați linkul din comentariul automat: `/preview/pr-N/seminar/`, unde N este numărul PR-ului. Comparați cu `/seminar/`, versiunea oficială.
4. Discutați propunerea, salvați eventualele corecturi în aceeași ramură și verificați actualizarea preview-ului.
5. Integrați propunerea după ce ați verificat rezultatul. Versiunea oficială se actualizează, iar preview-ul este retras. Dacă închideți PR-ul fără merge, versiunea oficială nu preia propunerea.

**Alternativă fără preview-uri:** dacă nu doriți automatizarea, dezactivați workflow-ul Pages și selectați **Deploy from a branch**, ramura implicită / `/docs`. Puteți continua revizuirea în **Files changed** și publica după merge.

**Consum și durată:** publicarea prin workflow personalizat nu intră sub limita flexibilă de 10 build-uri/oră, dar deployment-ul Pages are timeout de 10 minute. Runner-ele standard sunt gratuite în repository-uri publice. Grupați corecturile și consultați [limitele și exemplele de calcul](../organizare/pages-preview.md#limite-durată-și-costuri).

## Verificați dacă ați reușit

- [ ] Am adaptat pagina Markdown și am salvat-o.
- [ ] Am configurat GitHub Actions ca sursă Pages (sau alternativa simplă).
- [ ] Opțional: am comparat preview-ul PR-ului cu versiunea oficială.
- [ ] Am deschis site-ul sau pot verifica starea publicării ulterior.

**De reținut:** GitHub Pages publică fișierele din directorul `docs`, fără a transforma automat toate documentele în pagini web. Fișierul `.nojekyll` permite publicarea directă a surselor, iar JavaScript afișează conținutul Markdown în browser. Pentru a actualiza ghidul, modificați fișierul `docs/seminar/ghid.md` din ramura `main`. GitHub Pages poate publica și conținut dintr-un repository privat, în funcție de plan; acest lucru nu înseamnă că site-ul este privat.

[Documentație oficială: sursa de publicare](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

[Bonus: prezentări HTML versionate](../05-resurse/prezentari-html.md) · [Proiecte pentru acasă](../04-proiecte-acasa/README.md) · [Înapoi la început](../README.md)
