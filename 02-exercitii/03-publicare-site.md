# 3. Publicăm site-ul unui seminar

**20 de minute | opțional | demonstrație sau lucru individual**

Veți publica un ghid demonstrativ pentru studenți, fără funcții de catalog sau de administrare a activității din Moodle. Fișierul este deja pregătit în format Markdown. Nu este nevoie să scrieți cod HTML ori să instalați programe suplimentare.

## Pasul 1 — Personalizăm pagina

Deschideți [docs/seminar/ghid.md](../docs/seminar/ghid.md) în proiectul propriu, apoi selectați pictograma de editare. Modificați titlul și adăugați o cerință pentru un seminar pe care îl predați.

Salvați direct în `main`, cu mesajul `Adaptez ghidul seminarului`. Pagina HTML `docs/seminar/index.html` afișează automat conținutul fișierului Markdown printr-un script local, fără să modificați codul.

## Pasul 2 — Activăm GitHub Pages

Folosiți un repository public cu date fictive (în planul gratuit, publicarea dintr-un repository privat poate să nu fie disponibilă). Nu faceți public un repository privat care conține materiale reale sau date sensibile. În acel caz, urmăriți demonstrația formatorului sau folosiți un nou proiect public, exclusiv demonstrativ.

1. Deschideți **Settings → Pages** în proiectul propriu.
2. La **Build and deployment → Source**, selectați **Deploy from a branch**.
3. Alegeți ramura `main` și directorul `/docs`, apoi apăsați **Save**.
4. Așteptați publicarea. Dacă procesul durează, continuați celelalte activități. În fila **Actions** puteți urmări stadiul publicării. Adresa site-ului apare în **Settings → Pages**.
5. Deschideți adresa afișată. De regulă, va fi `https://UTILIZATOR.github.io/NUME-REPOSITORY/` (exemplu de structură, nu link funcțional). Din pagina principală, alegeți **Seminar demonstrativ** sau adăugați `/seminar/` la adresă.

## Verificați dacă ați reușit

- [ ] Am adaptat pagina Markdown și am salvat-o.
- [ ] Am configurat sursa `main` / `docs` (dacă publicarea este posibilă).
- [ ] Am deschis site-ul sau pot verifica starea publicării ulterior.

**De reținut:** GitHub Pages publică fișierele din directorul `docs`, fără a transforma automat toate documentele în pagini web. Fișierul `.nojekyll` permite publicarea directă a surselor, iar JavaScript afișează conținutul Markdown în browser. Pentru a actualiza ghidul, modificați fișierul `docs/seminar/ghid.md` din ramura `main`. GitHub Pages poate publica și conținut dintr-un repository privat, în funcție de plan; acest lucru nu înseamnă că site-ul este privat.

[Documentație oficială: sursa de publicare](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

[Bonus: prezentări HTML versionate](../05-resurse/prezentari-html.md) · [Proiecte pentru acasă](../04-proiecte-acasa/README.md) · [Înapoi la început](../README.md)
