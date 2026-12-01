# 2. Revizuim un material împreună

**25 de minute | în perechi | esențial**

Un coleg sugerează ca fișa de seminar să conțină și o întrebare de reflecție. Vrem să analizăm propunerea înainte de a o integra. Vom folosi o ramură de lucru (*branch*) și un *pull request* (PR).

## Pasul 1 — Pregătim propunerea, fără să schimbăm varianta de bază

În repository-ul propriu, deschideți [fișa de seminar](../03-modele-didactice/fisa-seminar.md), aflată în `main`, apoi apăsați creionul de editare.

Adăugați la finalul fișei:

```markdown
## Întrebare de reflecție

Ce ar putea face studentul imediat după ce primește feedbackul formulat de dumneavoastră?
```

Apăsați **Commit changes...**. Introduceți mesajul `Adaug întrebare de reflecție`. Selectați **Create a new branch for this commit and start a pull request** (sau opțiunea echivalentă), numiți ramura `revizuire-seminar` și apăsați **Propose changes**.

## Pasul 2 — Deschidem propunerea spre discuție

Asigurați-vă că `base` este `main` și `compare` este `revizuire-seminar`, ambele în proiectul propriu. Apăsați **Create pull request**. Titlu sugerat: `Îmbunătățirea fișei de seminar prin reflecție`.

În descriere, răspundeți scurt la două întrebări: Ce am schimbat? De ce ajută această schimbare în învățare?

## Pasul 3 — Oferim feedback în perechi

Arătați PR-ul colegului și deschideți **Files changed**. Colegul citește textul și propune o îmbunătățire concretă. Dacă proiectul este public, îi puteți trimite linkul și poate lăsa un comentariu în GitHub din contul său; dacă este privat, arătați ecranul sau acordați explicit acces din Settings → Collaborators. Nu este obligatoriu să acordați acces de editare.

Model de feedback: „Întrebarea invită la reflecție. Aș cere și un exemplu de acțiune, pentru ca răspunsul să fie verificabil.”

Schimbați rolurile. Dacă timpul permite, autorul poate actualiza textul în ramura `revizuire-seminar`; noul commit va apărea în PR.

## Pasul 4 — Decidem și integrăm

Autorul răspunde scurt: ce acceptă sau nu și de ce. Dacă propunerea este potrivită, apăsați **Merge pull request → Confirm merge**. Reveniți în `main` și verificați că întrebarea apare în fișă. Nu este obligatoriu să ștergeți ramura după integrare.

## Punct de control

- [ ] Am creat o ramură și un PR în propriul proiect.
- [ ] Am citit diferențele și am primit sau oferit o sugestie.
- [ ] Am integrat propunerea (sau am motivat de ce nu o integrez încă).

**Dacă nu mai este timp:** lăsați PR-ul deschis și reluați acest pas acasă. Un PR deschis este deja o propunere clară, nu o greșeală.

### Opțional — o observație pentru mai târziu

În fila **Issues → New issue**, deschideți o sarcină numită `Revizuirea criteriilor de evaluare`, cu o descriere concretă. Dacă fila Issues nu este disponibilă, activați-o din Settings → General → Features → Issues, în proiectul propriu.

[Bonus PDF și AI](../05-resurse/pdf-markdown-ai.md) · [Exercițiul 3 (opțional)](03-publicare-site.md) · [Înapoi la început](../README.md)
