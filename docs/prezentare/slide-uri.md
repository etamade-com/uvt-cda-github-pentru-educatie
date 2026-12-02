<!-- section: CDA 2026 · UVT; layout: cover -->
# Introducere în utilizarea GitHub pentru educație

Cum elaborăm, revizuim și distribuim materialele didactice?

**Adrian Marinescu**

Senior Software Engineer și AI Ambassador · Fondator ETAMADE

5 decembrie 2026 · 10:15–12:45

> Un material didactic cu propriul istoric al modificărilor.

<!-- notes
Licență pentru materialul didactic original: CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. Autor: Adrian Marinescu (ETAMADE). Sursa: https://github.com/etamade-com/uvt-cda-github-pentru-educatie. La reutilizare, indicați modificările; siglele și materialele terților sunt excluse.

Bună dimineața! Eu lucrez în domeniul dezvoltării software, iar dumneavoastră vă ocupați de formarea profesorilor. Nu suntem aici să învățăm programare, ci să vedem ce putem împrumuta din felul în care informaticienii își organizează munca. Spuneți publicului că prezentarea este deschisă în browser, iar spre final veți dezvălui cum este construită și cum o putem modifica.

Surse:
- https://cda.uvt.ro/conferinta-cda-2026/
- Sigla CDA–UVT (fișier original furnizat de formator): https://cda.uvt.ro/wp-content/uploads/2022/11/cropped-Logo-CDA-03-1.png
- Identitate vizuală ETAMADE: https://etamade.ro/ și https://github.com/etamade-com/website
-->

---

<!-- section: 01 / De ce Git?; layout: files -->
# Care dintre ele este varianta finală?

Imaginați-vă că urmăriți proiectul de lecție al unui student aflat în practică.

## Patru fișiere. Același proiect.
- `Proiect_lectie.docx`
- `Proiect_lectie_corectat.docx`
- `Proiect_lectie_dupa_mentor.docx`
- `Proiect_lectie_FINAL_FINAL.docx`

## Ce ne-ar interesa de fapt?
- Ce a schimbat studentul?
- De ce a schimbat?
- Ce a învățat din observațiile mentorului?

> Dacă vedem doar rezultatul, cum mai putem înțelege progresul studentului?

<!-- notes
Invitați participanții să ridice mâna dacă recunosc situația. Cereți un exemplu din practică pedagogică, din elaborarea unei fișe sau a unei lucrări. Nu criticați Word: unele instrumente oferă deja un istoric al versiunilor. Problema apare când versiunile și explicațiile modificărilor se pierd printre e-mailuri și conversații. Git este deosebit de util când avem un întreg proiect și fișiere text, nu pentru compararea vizuală a fișierelor Word.
-->

---

<!-- section: 01 / De ce Git?; layout: steps -->
# Un proiect de lecție nu se naște perfect.

De la prima idee la lecția predată, studentul revine asupra alegerilor sale.

## Proiectează
Formulează obiectivele și alege activitățile.

## Primește feedback
Mentorul identifică aspectele care necesită îmbunătățiri.

## Revizuiește
Studentul schimbă materialul și explică de ce.

## Reflectează
După lecție, notează ce ar face diferit.

> Cum păstrăm fiecare etapă, fără să adunăm zeci de fișiere?

<!-- notes
Acesta este firul roșu al atelierului. Întrebați cine folosește jurnalul reflexiv, portofoliul și feedbackul mentorului. Faceți legătura cu DigCompEdu: 1.3, practica reflexivă, și 4.3, feedback și planificare. Nu schimbăm pedagogia printr-o aplicație, ci facilităm documentarea revizuirilor.

Surse:
- https://uvt.ro/educatie/studii-la-uvt/formarea-cadrelor-didactice/
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
- https://doi.org/10.1080/0969595980050102
-->

---

<!-- section: 01 / De ce Git?; layout: cards -->
# Ce legătură are GitHub cu DPPD?

Să vedem cum ne poate ajuta GitHub în formarea viitorilor profesori.

## Proiectare didactică
Păstrăm variantele unui proiect de lecție, ale unei fișe sau ale unei grile de evaluare.

## Mentorat și reflecție
Discutăm o modificare concretă, apoi urmărim felul în care a fost aplicată.

## Resurse și colaborare
Adaptăm materiale împreună cu alți profesori, pentru contexte diferite.

> Astăzi încercăm toate acestea direct în browser, fără programare.

<!-- notes
Faceți legătura cu formarea psihopedagogică la UVT: proiectarea, organizarea și evaluarea activităților instructiv-educative, utilizarea tehnologiilor digitale și diferențierea. Exemplele sunt propuneri didactice, nu cerințe DPPD. Faceți legătura cu tema conferinței CDA: AI poate genera materiale, profesorul le verifică din perspectivă pedagogică și etică, iar Git permite urmărirea revizuirilor.

Surse:
- https://cda.uvt.ro/conferinta-cda-2026/
- https://uvt.ro/educatie/studii-la-uvt/formarea-cadrelor-didactice/
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
-->

---

<!-- section: 01 / Parcursul atelierului; layout: table -->
# Ce facem împreună astăzi?

Două ore și jumătate. Un singur proiect de lucru, pe care îl dezvoltăm pas cu pas.

| Interval | Activitate |
| --- | --- |
| 10:15–10:45 | GitHub în educație și inteligența artificială |
| 10:45–11:00 | Cont GitHub și propria copie a proiectului |
| 11:00–11:20 | Modificăm o fișă și păstrăm versiunea |
| 11:20–11:45 | Revizuim o fișă împreună |
| 11:45–11:50 | Pauză |
| 11:50–12:00 | Bonus: PDF → Markdown → AI |
| 12:00–12:10 | Rezolvăm un conflict între două propuneri |
| 12:10–12:25 | Publicăm și verificăm materiale pe web |
| 12:25–12:35 | Rezervă / activitate cu AI |
| 12:35–12:45 | Proiecte pentru acasă, concluzii |

> Ne propunem să creăm un spațiu de lucru, să salvăm o modificare și să discutăm o propunere.

<!-- notes
La 12:45 ne dorim ca participanții să înțeleagă un repository, un commit și un pull request. Accentul cade pe înțelegerea conceptelor, nu pe finalizarea formală a trei cursuri. Organizați participanții în cel puțin șase perechi. Pages și editarea prezentării pot fi demonstrate de formator dacă timpul este limitat.

Surse:
- https://cda.uvt.ro/conferinta-cda-2026/
- https://github.com/skills/introduction-to-github
- https://github.com/skills/communicate-using-markdown
- https://github.com/skills/github-pages
-->

---

<!-- section: 02 / Istoria Git; layout: steps -->
# Cum a apărut Git?

Linus Torvalds avea nevoie de o metodă rapidă de integrare a contribuțiilor la Linux.

## 1991–2002
**Modificări prin e-mail**

Programatorii își trimiteau modificările prin e-mail.

## 2002–2005
**BitKeeper**

Echipa folosea un program care păstra istoricul modificărilor.

## 2005
**Git**

Torvalds creează Git pentru a ușura lucrul în echipă.

> Mai mulți oameni pot lucra separat, fără să piardă istoricul comun.

<!-- notes
Linux este nucleul unui sistem de operare, iar Torvalds este inițiatorul lui. Git nu este primul sistem de control al versiunilor. Când comunitatea Linux a pierdut accesul gratuit la BitKeeper, proiectul a avut nevoie de o alternativă. Un exemplu din educație: zece mentori care propun modificări la aceeași rubrică de practică.

Surse:
- https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git.html
-->

---

<!-- section: 02 / Concepte; layout: compare -->
# Git nu este același lucru cu GitHub.

Git poate fi folosit și pe propriul calculator, fără un cont online.

## Git — instrumentul
Păstrează versiunile proiectului. Ne permite să comparăm și să reunim modificările.

## GitHub — platforma
Ne permite să păstrăm proiectele online, să lucrăm împreună și să publicăm materiale.

> GitLab, Bitbucket și Codeberg folosesc aceeași tehnologie Git. GitHub oferă și beneficii pentru educație, exerciții și publicare web.

<!-- notes
Git este open source; GitHub este un serviciu online. Nu confundați tehnologia cu platforma. Word și Google Docs au propriile funcții de istoric. Git păstrează istoricul întregului proiect și permite lucrul pe ramuri și revizuirea mai multor fișiere.

Surse:
- https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F
- https://about.gitlab.com/
- https://bitbucket.org/product
- https://codeberg.org/
- https://learn.github.com/skills
-->

---

<!-- section: 02 / Concepte; layout: steps -->
# Commit: păstrăm o versiune a proiectului

Nu mai salvăm câte un dosar nou de fiecare dată când schimbăm ceva.

## Prima schiță
- `lectie.md`
- `fisa-lucru.md`
- `reflectie.md`

## După mentorat
- `lectie.md` **← revizuit**
- `fisa-lucru.md`
- `reflectie.md`

## După predare
- `lectie.md`
- `fisa-lucru.md`
- `reflectie.md` **← completat**

> Putem reveni la o versiune anterioară și putem afla ce am schimbat și de ce.

<!-- notes
Un commit consemnează o versiune a proiectului. Git identifică obiectele prin hash-uri și reutilizează conținutul identic. Un repository poate conține documente Word sau prezentări PowerPoint, dar modificările din fișierele Markdown sunt mult mai ușor de analizat.

Surse:
- https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F
-->

---

<!-- section: 02 / Concepte; layout: code -->
# Ce a schimbat studentul după feedback?

Git ne arată, rând cu rând, diferențele dintre două versiuni.

```diff
- Elevii vor înțelege reciclarea.
+ Elevii vor sorta corect cel puțin 4 din 5 deșeuri,
+ după tipul materialului.
```

**Commit:** Reformulează obiectivul în termeni observabili.

Ce putem observa? Cum verificăm învățarea?

> Nu evaluăm doar textul nou. Ne interesează raționamentul pedagogic din spatele lui.

<!-- notes
Exemplul este fictiv. Întrebați ce s-a îmbunătățit din perspectivă pedagogică. Prima variantă este vagă; a doua precizează comportamentul observabil și criteriul de reușită. Următorul pas: o activitate de sortare și evaluare printr-o sarcină similară. Biggs (1996): alinierea constructivă. Git face modificarea vizibilă, nu judecă automat calitatea obiectivului.

Surse:
- https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F
- https://doi.org/10.1007/BF00138871
- https://www.tudublin.ie/explore/about-the-university/academic-affairs/teaching-and-learning/guidance/curriculum-design/constructive-alignment/
-->

---

<!-- section: 02 / Concepte; layout: steps -->
# De la o propunere la o versiune comună

Cum am lucra dacă am revizui împreună o fișă de observare a lecției?

## Repository
Spațiul în care păstrăm fișierele și istoricul lor.

## Branch
O variantă de lucru separată de cea principală.

## Commit
O versiune salvată, cu un mesaj explicativ.

## Pull request
O invitație de a analiza modificările propuse.

## Merge
Adăugăm modificările acceptate la versiunea principală.

> Issue = o observație, o întrebare sau o sarcină de rezolvat. Putem testa o schimbare fără a afecta versiunea de bază.

<!-- notes
Păstrați termenii englezi pentru ca participanții să îi recunoască în interfață. Branch este o ramură de lucru; main este ramura principală. Un pull request propune integrarea unei modificări și permite comentarii asupra acesteia. Operațiunea merge integrează modificările. Un issue consemnează o observație sau o sarcină distinctă. Un conflict trebuie rezolvat de oameni, nu prin aprobare automată.

Surse:
- https://github.com/skills/introduction-to-github
- https://docs.github.com/en/pull-requests/reference/pull-request-reviews
-->

---

<!-- section: 02 / Concepte; layout: cards -->
# Git, inteligență artificială și blockchain

Trei domenii diferite în care contează să știm cum au evoluat informațiile.

## Git
Putem urmări versiunile unui document și legăturile dintre ele.

## Inteligență artificială
Cercetătorii păstrează versiunile datelor și ale modelelor pentru a compara rezultatele.

## Blockchain
În sisteme precum Bitcoin, înregistrările sunt legate între ele și verificate după reguli comune.

> Git, blockchain și AI nu sunt același lucru. Au scopuri și reguli diferite.

<!-- notes
Explicați principiile comune fără a sugera o filiație istorică sau tehnică falsă. Hugging Face Hub utilizează repository-uri bazate pe Git pentru modele și date. Git nu utilizează mecanismele de consens specifice unui blockchain. Exemplu universitar: păstrăm versiunea unei fișe generate cu AI și pe cea verificată de profesor.

Surse:
- https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F
- https://huggingface.co/docs/hub/main/en/index
- https://developer.bitcoin.org/reference/block_chain.html
-->

---

<!-- section: 02 / Pedagogie; layout: compare -->
# Putem urmări progresul, nu doar rezultatul final?

Un portofoliu didactic poate include dovezi ale progresului și reflecții asupra acestuia.

## Portofoliul
Ce a realizat studentul?

Proiectul de lecție, fișele de lucru, resursele, reflecția după practică.

## Istoricul
Cum a ajuns aici?

Ce a propus, ce feedback a primit, ce a revizuit și de ce.

> Numărul de commit-uri nu măsoară calitatea învățării și nu dovedește autoratul.

<!-- notes
UVT prevede portofoliul didactic la absolvirea programului de formare psihopedagogică. GitHub nu este obligatoriu și nu înlocuiește regulamentele. Propuneți utilizarea GitHub pentru componente textuale ale portofoliului, cu exemple fictive sau în spații cu acces restricționat, numai cu acordul instituției. Git nu dovedește identitatea, autenticitatea, calitatea predării sau absența AI. Combinați portofoliul cu reflecție, dialog și observare.

Surse:
- https://uvt.ro/educatie/studii-la-uvt/formarea-cadrelor-didactice/
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
- https://doi.org/10.1080/0969595980050102
-->

---

<!-- section: 03 / GitHub Education; layout: compare -->
# Ce avantaje avem cu un cont academic?

GitHub Education oferă beneficii profesorilor și studenților, după confirmarea statutului academic.

## Cadre didactice
Adăugați adresa instituțională și solicitați verificarea. Profesorii eligibili pot primi Copilot Pro gratuit.

[Solicitați beneficiile academice](https://github.com/settings/education/benefits)

## Studenți
Studenții cu statut academic confirmat au acces la beneficii educaționale și la Copilot Student.

[Student Developer Pack](https://education.github.com/pack)

> Verificarea poate dura câteva zile. Astăzi lucrăm și cu un cont gratuit.

<!-- notes
Solicitați verificarea statutului de cadru didactic după atelier. GitHub poate cere documente justificative privind afilierea la instituție. Explicați că adresa de e-mail instituțională nu garantează aprobarea cererii și nu colectați acte de la participanți. Student Developer Pack este destinat studenților eligibili.

Surse:
- https://docs.github.com/en/education/about-github-education/github-education-for-teachers/apply-to-github-education-as-a-teacher
- https://github.com/settings/education/benefits
- https://education.github.com/pack
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-teachers-and-os-maintainers
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students
-->

---

<!-- section: 03 / Copilot; layout: numbers -->
# Ce putem face cu GitHub Copilot?

Un asistent cu care putem pregăti texte, înțelege Markdown și crea pagini web.

## Copilot Pro
**1.500**

credite AI pe lună (exemplu de alocare)

## Exemplu UVT
**1.500**

credite AI pe lună, primite de un profesor UVT

> Cadrele didactice eligibile pot beneficia gratuit de Copilot Pro. Creditele reprezintă un buget de utilizare, nu un număr fix de întrebări. Verificați limita din cont. [Planurile Copilot](https://docs.github.com/en/copilot/get-started/plans), reper: 1 decembrie 2026.

<!-- notes
Cadrele didactice eligibile, cu statut academic confirmat, pot activa Copilot Pro gratuit. Studenții au Copilot Student, cu condiții proprii. Documentația GitHub consultată la 1 decembrie 2026 indică pentru planul Copilot Pro 1.000 de credite de bază și 500 de credite suplimentare (flex allotment), în total 1.500 pe lună. Aceeași valoare a fost observată de formator în contul unui cadru didactic UVT. Componenta suplimentară poate varia, iar eligibilitatea academică și numărul de credite trebuie verificate în cont. Pentru comparație, planurile comerciale Pro+ și Max includ la această dată 7.000, respectiv 20.000 de credite lunare. Activarea Copilot nu este obligatorie pentru exerciții.

Surse:
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-teachers-and-os-maintainers
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students
- https://docs.github.com/en/copilot/get-started/plans
- https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing
-->

---

<!-- section: 03 / Copilot; layout: steps -->
# AI propune, profesorul decide.

Exemplu: pregătim o activitate pentru seminarul de pedagogie despre evaluarea formativă.

## Stabilim scopul
Ce ar trebui să învețe studenții?

## Cerem o propunere
Un exemplu de la clasă și câteva întrebări pentru studenți.

## Verificăm
Este corectă? Îi ajută pe studenți să atingă obiectivul?

## Revizuim
Adaptăm textul și consemnăm ce am schimbat.

> Nu introducem date despre elevi sau studenți în instrumente AI neautorizate.

<!-- notes
Faceți legătura cu temele CDA privind inteligența artificială generativă, evaluarea și etica. Comparați versiunea generată și cea revizuită. Istoricul documentează revizuirea, fără a constitui o metodă de detectare a utilizării AI. Profesorul verifică sursele, obiectivul și activitatea.

Surse:
- https://cda.uvt.ro/conferinta-cda-2026/
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
- https://www.tudublin.ie/explore/about-the-university/academic-affairs/teaching-and-learning/guidance/curriculum-design/constructive-alignment/
-->

---

<!-- section: 04 / Lucru practic · 10:45–11:00; layout: activity -->
# Să trecem la treabă!

Avem nevoie doar de un browser și de un cont GitHub.

## Pregătire
1. Intrați pe [github.com](https://github.com/) și autentificați-vă.
2. Verificați adresa de e-mail, dacă este necesar.
3. Deschideți [repository-ul atelierului](../../README.md).

## Lucrăm cu grijă
- Folosim numai exemple fictive.
- Nu partajăm parole.
- Dacă ne blocăm, urmărim demonstrația colegului.

> Nu este nevoie de aprobarea cererii GitHub Education sau de acces la Copilot.

<!-- notes
10:45–11:00. Acordați timp pentru autentificare și 2FA dacă este necesar. Verificarea statutului academic poate avea loc după atelier. Explicați diferența dintre un repository public și unul privat. Participanții care nu reușesc să se autentifice pot urmări demonstrația unui coleg și relua exercițiul ulterior.
-->

---

<!-- section: 04 / Lucru practic · 10:45–11:00; layout: activity -->
# Fiecare cu propriul dosar digital

Pornim de la același șablon, dar modificările fiecăruia rămân în proiectul propriu.

## Ce facem acum
1. În repository-ul atelierului, selectați **Use this template**.
2. Selectați **Create a new repository**, apoi contul propriu.
3. Nume: `atelier-github-educatie`.
4. Alegeți Public sau Private, apoi creați proiectul.

## Verificăm rezultatul
- [ ] Vă vedeți numele lângă proiect.
- [ ] Găsiți `README.md` și directoarele cu exerciții.
- [ ] Lucrați în copia proprie, nu în proiectul atelierului.

> [Exercițiul 0: pregătim spațiul de lucru](../../02-exercitii/00-pregatire.md). Un proiect public poate fi citit de oricine, dar modificat numai de persoane autorizate.

<!-- notes
Demonstrați crearea unui proiect din șablon, folosind repository-ul atelierului. Participanții nu trebuie să creeze un fork. Explicați că un cititor poate face o copie în contul său (fork) și propune o modificare, fără drept de scriere în proiectul original. Nu invitați cititori doar pentru a consulta materiale publice. Consultați 05-resurse/acces-si-colaborare.md. Recomandați un repository public numai celor care acceptă vizibilitatea activității și folosesc exemple fictive. Primele exerciții pot fi realizate și într-un repository privat, însă publicarea prin Pages poate să nu fie disponibilă în planul gratuit. Sursa: https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template
-->

---

<!-- section: 05 / Markdown; layout: code -->
# Cum scriem un material ușor de revizuit?

În Markdown scriem text obișnuit. Câteva semne ne ajută să obținem titluri, liste și linkuri.

```markdown
# Practică pedagogică
## Înainte de lecție
- Alegeți obiectivele
- Pregătiți resursele
- [ ] Proiect de lecție
- [x] Fișă de lucru
```

## Rezultatul
**Practică pedagogică**
- Alegeți obiectivele
- Pregătiți resursele
- [ ] Proiect de lecție
- [x] Fișă de lucru

> Vedem exact ce s-a modificat în text. [Markdown pe scurt](../../05-resurse/markdown-pe-scurt.md).

<!-- notes
11:00. Demonstrați funcția **Preview** din editorul GitHub. Markdown nu înlocuiește Word pentru tabele complexe sau proiecte de lecție cu aspect fix. Este potrivit pentru instrucțiuni, fișe scurte, resurse web, reflecții și comentarii. Folosiți titluri ierarhice, linkuri descriptive și text alternativ.

Surse:
- https://github.com/skills/communicate-using-markdown
- https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax
-->

---

<!-- section: 05 / Exercițiul 1 · 11:00–11:20; layout: activity -->
# Prima modificare: o fișă de seminar

Pornim de la o fișă de seminar despre evaluarea formativă.

## Pașii
1. Deschideți `03-modele-didactice/fisa-seminar.md`.
2. Selectați pictograma de editare și reformulați obiectivul.
3. Adăugați o sarcină sau un criteriu de reușită.
4. Apăsați **Preview** pentru a vedea cum arată fișa.
5. Selectați **Commit changes** și explicați modificarea.

## Verificăm rezultatul
- [ ] Fișa conține modificările dorite.
- [ ] Am salvat versiunea și am explicat modificarea.
- [ ] Am consultat istoricul (**History**).

> [Urmați instrucțiunile exercițiului 1](../../02-exercitii/01-prima-modificare.md).

<!-- notes
Alocați 5 minute demonstrației, 10 minute lucrului individual și 5 minute verificării. Modelul este fictiv. Obiectivul sugerat în exercițiu este formulat în termeni observabili. Participanții îl pot adapta. Arătați exact unde găsesc istoricul, fără a le cere să învețe comenzi Git.
-->

---

<!-- section: 05 / Exercițiul 1; layout: compare -->
# Ce scriem când salvăm o modificare?

Un mesaj bun ne ajută să înțelegem versiunea chiar și peste un semestru.

## Mesaj vag
`Update`

Ce s-a actualizat? De ce? Nu putem afla din mesaj.

## Mesaj clar
`Adaugă un criteriu de evaluare`

Ne spune ce am schimbat, fără să deschidem toate versiunile.

> Cum ați descrie modificarea unei fișe de lucru pentru elevi cu ritmuri diferite?

<!-- notes
Folosiți slide-ul în momentul primului commit. Exemple: Reformulează obiectivul lecției; Adaugă o variantă cu sprijin vizual; Actualizează bibliografia. Nu impuneți convențiile de redactare a mesajelor de commit din dezvoltarea software.
-->

---

<!-- section: 05 / Markdown și pedagogie; layout: code -->
# De la obiectiv la activitate și evaluare

Un exemplu de fișă pentru seminarul de pedagogie, în spiritul alinierii constructive.

```markdown
# Evaluarea formativă
## Obiectiv
- Studenții formulează sugestii concrete de îmbunătățire.
## Activitate
1. Analizați un caz fictiv.
2. Rescrieți feedbackul în perechi.
## Evaluare
- [ ] Argumentați o modificare.
```

## Ce verificăm?
Obiectivul descrie ce va face studentul. Activitatea îl pregătește pentru această sarcină. Evaluarea urmărește dovezi ale învățării.

> Biggs (1996) — alinierea constructivă.

<!-- notes
Structura tehnică nu este scopul în sine. Invitați participanții să propună o activitate sau un criteriu adecvat. Evidențiați legătura dintre rezultatul așteptat, experiența de învățare și evaluare.

Surse:
- https://doi.org/10.1007/BF00138871
- https://www.tudublin.ie/explore/about-the-university/academic-affairs/teaching-and-learning/guidance/curriculum-design/constructive-alignment/
-->

---

<!-- section: 06 / Exercițiul 2 · 11:20–11:45; layout: activity -->
# Revizuim un material împreună

Propunem o modificare fără să schimbăm fișa originală.

## Pașii
1. Modificați o sarcină din fișa de seminar.
2. Salvați într-o ramură nouă: `revizuire-seminar`.
3. Deschideți propunerea (**Pull request**).
4. Cereți părerea unui coleg.
5. Dacă sunteți de acord și aveți dreptul necesar, acceptați modificarea (**Merge**).

## Verificăm rezultatul
- [ ] O propunere vizibilă în pull request.
- [ ] O observație de la coleg.
- [ ] O decizie argumentată: acceptare sau revizuire.

> [Exercițiul 2: revizuire colegială](../../02-exercitii/02-revizuire-colegiala.md). Dacă timpul este limitat, ne oprim la deschiderea pull request-ului.

<!-- notes
Demonstrați crearea ramurii și compararea versiunilor înainte de integrare. Participanții pot discuta direct dacă accesul la repository-ul privat nu permite comentarii. În repository-urile publice, discutați numai exemple fictive. Nu cereți să se acorde drepturi de scriere tuturor. Un cititor poate comenta o propunere publică sau trimite o sugestie dintr-un fork, dar nu poate salva modificări în proiectul original. Pentru proiectele de echipă, explicați protejarea ramurii principale și aprobarea colegială; în proiectele individuale nu impuneți o aprobare imposibil de obținut. Folosiți slide-ul următor pentru criteriile feedbackului. Fișa din acest exercițiu nu este afișată pe site: analizați diferențele în Files changed. Demonstrația preview-urilor are loc în secțiunea GitHub Pages, cu o sursă Markdown publicată.
-->

---

<!-- section: 06 / Lucru în perechi; layout: compare -->
# Feedbackul trebuie să indice o direcție de îmbunătățire.

Un coleg prezintă, celălalt oferă o sugestie. Apoi schimbăm rolurile.

## Autorul
Arătați ce ați modificat.

Explicați ce ați vrut să obțineți și ce întrebare aveți.

## Colegul
Oferiți o sugestie concretă.

Ce este deja clar? Ce ați schimba? Scrieți observația în propunere sau discutați-o direct.

> Fiecare primește o sugestie și decide cum o folosește. Black & Wiliam (1998); Hattie & Timperley (2007).

<!-- notes
Formați cel puțin șase perechi. Folosiți trei întrebări: unde vreau să ajung, cum progresez, care este următorul pas? Feedbackul vizează sarcina și criteriile, nu persoana. Dacă nu aveți acces la proiectul privat, discutați oral, apoi autorul consemnează sugestia.

Surse:
- https://docs.github.com/en/pull-requests/reference/pull-request-reviews
- https://doi.org/10.1080/0969595980050102
- https://doi.org/10.3102/003465430298487
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
-->

---

<!-- section: 06 / Pauză · 11:45–11:50; layout: quote -->
# Ne revedem în cinci minute.

Ce am realizat până acum?

- Propriul proiect.
- O versiune salvată.
- O propunere și o sugestie de la coleg.

> Urmează două utilizări concrete: pregătim texte pentru AI și publicăm materiale pe web.

<!-- notes
Pauză. Ajutați participanții care doresc sprijin. Dacă grupul este în urmă, scurtați demonstrația privind AI și prezentați GitHub Pages numai în proiectul formatorului.
-->

---

<!-- section: 07 / Bonus · PDF și AI · 11:50–12:00; layout: compare -->
# Un PDF scanat? Convertiți-l o singură dată.

Dacă folosim același articol în mai multe conversații, merită să păstrăm și o copie Markdown.

## Dacă trimitem mereu PDF-ul
**PDF scanat**
- Prima conversație → citirea scanării
- A doua conversație → citirea scanării
- A treia conversație → citirea scanării

## O singură conversie
**Transcriem și verificăm textul**
- Prima conversație → textul pregătit
- A doua conversație → același text
- A treia conversație → același text

> Astfel putem reduce consumul de credite AI. Economia depinde de instrumentul folosit.

<!-- notes
OCR = recunoașterea optică a caracterelor din imagini. Textul selectabil din PDF-uri poate fi extras direct. Exemplu pentru DPPD: un articol scanat despre evaluarea formativă, utilizat pentru seminar, studiu de caz și fișă. OpenAI Responses API poate procesa atât textul, cât și imaginile paginilor din PDF. În Copilot, costurile depind de model și de tokenii procesați la intrare, la ieșire și prin mecanismele de cache. Nu toate serviciile repetă OCR și nu putem garanta un anumit procent de reducere a consumului. Markdown consumă în continuare tokeni.

Surse:
- https://developers.openai.com/api/docs/guides/file-inputs
- https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing
- https://docling-project.github.io/docling/reference/pipeline_options/
-->

---

<!-- section: 07 / Bonus · PDF și AI; layout: activity -->
# Cum pregătim un articol pentru AI?

Exemplu: un articol despre evaluarea formativă, pe care vrem să-l folosim la mai multe seminarii.

## Ce îi cerem asistentului AI
Transcrie documentul în Markdown. Nu rezuma și nu inventa text. Păstrează titlurile, tabelele simple și reperele de pagină. Marchează pasajele neclare cu [ilizibil].

## Ce facem apoi?
1. Verificăm diacriticele, citatele, paginile și tabelele.
2. Păstrăm PDF-ul și copia `.md`.
3. Refolosim copia sau doar pasajele necesare.

> [Ghidul și promptul complet](../../05-resurse/pdf-markdown-ai.md). Păstrăm PDF-ul original pentru citate și imagini.

<!-- notes
Prezentați fragmentul fictiv din repository drept exemplu de text transcris. AI poate omite sau inventa pasaje, iar un document lung poate necesita conversie pe secțiuni. Docling poate rula local, dar necesită instalare. Pentru analiza diagramelor trimitem pagina relevantă. Nu publicați materiale protejate fără drept de utilizare și nici date sensibile.

Surse:
- https://docling-project.github.io/docling/
- https://docling-project.github.io/docling/getting_started/quickstart/
- https://developers.openai.com/api/docs/guides/file-inputs
-->

---

<!-- section: 07b / Conflicte · 12:00–12:10; layout: compare -->
# Ce se întâmplă dacă doi colegi schimbă aceeași cerință?

Pornim de la textul „Formulați un mesaj de feedback pentru un elev.”

## Prima propunere
Formulați un mesaj de feedback care evidențiază o reușită a elevului.

## A doua propunere
Formulați un mesaj de feedback care indică următorul pas al elevului.

> După acceptarea primei propuneri, GitHub nu poate alege singur ce să păstreze. Apare un conflict.

<!-- notes
Explicați că un conflict nu este o greșeală a autorilor. Git poate integra automat multe modificări, dar două schimbări incompatibile ale aceluiași rând necesită o decizie. Ambele ramuri trebuie create din aceeași versiune, înainte de primul merge. Folosiți fișa cerinta-conflict.md, separată de exercițiile anterioare. Exemplul funcționează și când cei doi autori sunt colaboratori autorizați.
Sursa: https://docs.github.com/en/pull-requests/reference/merge-conflicts
-->

---

<!-- section: 07b / Conflicte · exercițiu; layout: activity -->
# Să provocăm un conflict, în mod intenționat

Lucrăm într-o copie proprie, cu două propuneri pentru aceeași fișă.

## Pașii
1. Deschidem [fișa de lucru](../../03-modele-didactice/cerinta-conflict.md) din main.
2. Schimbăm cerința și deschidem primul PR.
3. Revenim în main și deschidem al doilea PR, cu altă formulare.
4. Acceptăm primul PR și revenim la al doilea.

## Ce observăm?
GitHub ne cere să rezolvăm conflictul înainte de integrare.

> [Exercițiul 2b: pașii compleți](../../02-exercitii/02b-rezolvare-conflicte.md).

<!-- notes
Alocați aproximativ 2 minute explicației, 4 minute creării celor două propuneri și 4 minute rezolvării. Dacă participanții sunt în urmă, folosiți două PR-uri pregătite în copia demonstrativă. Nu acordați acces de scriere tuturor și nu modificați regulile de protecție pentru a grăbi exercițiul. În cazul unui fork, autorul actualizează propria ramură dacă administratorul nu are drept de editare. Nu este necesar Pages.
-->

---

<!-- section: 07b / Conflicte · rezolvare în browser; layout: code -->
# Cum rezolvăm conflictul în pull request?

Apăsăm **Resolve conflicts** și alegem ce va rămâne în material.

```text
<<<<<<< conflict-pas-urmator
Formulați un mesaj de feedback care indică următorul pas al elevului.
=======
Formulați un mesaj de feedback care evidențiază o reușită a elevului.
>>>>>>> main
```

## O formulare care păstrează ambele idei
Formulați un mesaj de feedback care evidențiază o reușită a elevului și îi indică următorul pas.

> Mark as resolved → Commit merge → verificăm textul → Merge pull request.

<!-- notes
Etichetele ramurilor din editor pot diferi. Eliminăm toate marcajele și înlocuim fragmentul cu formularea aleasă. Mark as resolved și Commit merge salvează rezolvarea în ramura propunerii, aducând și ramura de bază în aceasta. Nu modifică încă main. Verificați Files changed și aprobările necesare înainte de integrarea finală. Dacă Resolve conflicts este dezactivat, pot fi necesare drepturi suplimentare asupra ramurii sau un client Git local pentru conflicte complexe. Nu ocoliți protecțiile. Git nu decide calitatea pedagogică.
Sursa: https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/resolving-a-merge-conflict-on-github
-->

---

<!-- section: 08 / GitHub Pages · 12:10–12:25; layout: steps -->
# Dintr-un dosar de lucru, o pagină web

Resursele pe care vrem să le facem publice pot deveni un site simplu.

## Repository
Aici păstrăm materialele și istoricul lor.

## GitHub Pages
Transformă materialele pregătite în pagini pe care le putem distribui.

## Pagina web
Studenții deschid materialele printr-un link, fără cont GitHub.

> Un site Pages este, de regulă, public. Nu îl folosim pentru note, prezențe sau date personale.

<!-- notes
12:10. GitHub Pages publică site-uri statice, de exemplu HTML, CSS, JS sau Markdown folosind un generator sau un script de afișare. Acest proiect folosește .nojekyll și un script local care afișează conținutul Markdown. Un repository privat nu garantează că site-ul este privat. Prezentați site-ul demonstrativ publicat.

Surse:
- https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
- https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/changing-the-visibility-of-your-github-pages-site
-->

---

<!-- section: 08 / Exercițiul 3 · opțional; layout: activity -->
# Publicăm ghidul unui seminar

Modificăm un fișier Markdown și îl deschidem ca pagină web.

## Pașii
1. Deschideți `docs/seminar/ghid.md`.
2. Adaptați o cerință, apoi salvați un commit.
3. **Settings → Pages → GitHub Actions**.
4. În **Actions**, porniți publicarea pregătită în șablon.
5. Deschideți adresa afișată după publicare.

## Verificăm
- [ ] O modificare salvată.
- [ ] Putem deschide ghidul pe site.
- [ ] Numai materiale destinate publicului.

> [Exercițiul 3](../../02-exercitii/03-publicare-site.md) · [Ghid demonstrativ](../seminar/). Publicarea poate dura. Între timp, continuăm activitatea.

<!-- notes
Acordați prioritate demonstrației. Șablonul include workflow-ul de publicare și preview-uri. Activați GitHub Actions ca sursă Pages o singură dată. În Settings → Environments → github-pages, permiteți publicarea numai din ramura implicită. Verificați drepturile de editare conform ghidului 05-resurse/acces-si-colaborare.md. Propunerile externe nu declanșează sarcinile de publicare. În Actions, alegeți GitHub Pages — production and PR previews și Run workflow din ramura implicită. Dacă nu doriți preview-uri, alternativa este Deploy from a branch, main / docs. Disponibilitatea Pages depinde de plan și de vizibilitate. Dacă timpul permite, participanții pot publica propriul proiect. În proiectul propriu, linkul seminarului este adresa Pages urmată de /seminar/. Dacă nu este posibilă publicarea, continuați cu editarea și previzualizarea pe GitHub. Nu publicați proiecte care conțin date confidențiale sau materiale neautorizate. Sursa: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
-->

---

<!-- section: 08 / Prezentări ca resurse didactice; layout: quote -->
# Prezentarea de față este un exemplu practic.

Nu am nevoie de câte un PowerPoint nou la fiecare ediție a atelierului.

**Un fișier Markdown. Un site. Un istoric al modificărilor.**

Scriu conținutul ca text, Git păstrează versiunile, iar browserul îl afișează sub formă de diapozitive.

> Studenții primesc același link. Eu pot corecta materialul și pot explica ce am schimbat.

<!-- notes
Prezentați acum metoda de realizare a slide-urilor. Selectați butonul **Sursă** din prezentare, arătați textul Markdown al slide-ului curent, apoi explicați că aspectul este stabilit separat de HTML/CSS/JavaScript. Precizați că PPTX rămâne util când aspectul trebuie controlat foarte precis sau când folosim multe elemente vizuale complexe. Aceasta este o metodă complementară, nu o obligație.
-->

---

<!-- section: 08 / Prezentări ca resurse didactice; layout: steps -->
# Cum actualizăm un curs de la un semestru la altul?

Păstrăm același material și îl îmbunătățim de la o ediție la alta.

## Scriem
`slide-uri.md`

Titluri, liste și exemple în Markdown.

## Revizuim
Propunem o modificare

Un coleg poate citi propunerea; pentru modificările interne eligibile există și o pagină de previzualizare.

## Publicăm
Acceptăm modificarea

Studenții găsesc noua versiune la aceeași adresă.

> Încercați butonul **Sursă**: modificați local un exemplu, previzualizați-l, apoi salvați sursa în GitHub dacă doriți.

<!-- notes
Arătați întâi previzualizarea temporară (nu modifică repository-ul). Într-o copie de test cu Pages activat prin Actions, editați docs/prezentare/slide-uri.md într-o ramură și deschideți un pull request. Analizați Files changed și deschideți linkul publicat de bot. Comparați preview-ul cu versiunea oficială. După feedback, adăugați un commit în aceeași ramură; apoi integrați propunerea. După publicarea noii versiuni, reîncărcați site-ul oficial. Explicați că actualizarea nu este instantanee. Pentru o resursă utilizată la evaluare, puteți păstra o versiune prin tag/release și link către commit; adresa curentă a site-ului nu garantează accesul la o versiune fixă. Notele din Markdown sunt accesibile publicului dacă site-ul este public.
-->

---

<!-- section: 08 / Previzualizare și revizuire; layout: steps -->
# Cum verificăm o schimbare înainte de publicare?

Un coleg care are drept de editare propune o întrebare nouă pentru seminar.

## Propunem
Salvăm o propunere separat (pull request).

## Previzualizăm
Pentru propunerile interne eligibile, GitHub pregătește un link separat.

## Revizuim
Cititorii oferă observații, iar autorul revizuiește.

## Publicăm
După acord, acceptăm și publicăm modificarea.

> Cititorii externi pot propune schimbări, dar nu pornesc publicarea automată. [Cine poate modifica materialele?](../../05-resurse/acces-si-colaborare.md).

<!-- notes
Exemplu de CI/CD aplicat materialelor educaționale: GitHub Actions pregătește automat site-ul oficial din ramura implicită și versiunile de lucru din PR-uri eligibile. Arătați două file de browser: /prezentare/ și /preview/pr-12/prezentare/ (numărul 12 este ilustrativ; folosiți numărul real al PR-ului). Comentariul automat oferă linkurile după publicare. Modificați o propoziție din slide-uri, cereți feedback, salvați un nou commit și verificați actualizarea aceluiași URL. După merge, versiunea oficială se actualizează și preview-ul este retras. Dacă închideți fără merge, propunerea nu intră în versiunea oficială.

Funcția este inclusă în șablon; proprietarul activează GitHub Actions ca sursă Pages o singură dată. Previzualizările sunt publice, chiar dacă nu sunt destinate indexării. Pentru preview sunt acceptate numai propuneri interne (PR-uri fără statut de draft, către ramura implicită) ale autorilor cu drept de scriere; se verifică și dreptul persoanei care declanșează evenimentul. Propunerile din fork-uri sunt excluse înainte de alocarea unui runner. Se afișează numai cele trei surse Markdown prevăzute: prezentarea principală, exemplul de seminar și ghidul de seminar. Codul și designul provin din ramura implicită. Pentru alte fișiere folosiți Files changed; pentru modificări HTML/CSS/JS, testare locală. Nu publicați date personale ori materiale confidențiale. Nu confundați preview-ul publicat al PR-ului cu previzualizarea temporară din butonul Sursă. CI/CD este un exemplu de automatizare a fluxului editorial, nu de aprobare pedagogică automată. Dacă politica GitHub blochează evenimentul automat, administratorul autorizat poate folosi Run workflow din ramura implicită, conform ghidului de publicare. Nu dezactivați protecțiile pentru a demonstra funcția.

Surse:
- https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
- https://docs.github.com/en/actions
-->

---

<!-- section: 08 / GitHub Pages și limite; layout: numbers -->
# Cât durează și cât ne costă publicarea?

Pentru un material didactic de dimensiuni mici, publicarea poate dura câteva minute.

## Proiecte publice
**Gratuit**

Publicarea obișnuită cu instrumentele standard GitHub.

## Exemplu de durată
**2–4 min**

Timp orientativ, fără așteptarea în coadă.

> Nu publicați fiecare corectură minoră separat. [Limite și exemple de calcul](../../organizare/pages-preview.md).

<!-- notes
Documentație consultată la 2 decembrie 2026. GitHub menționează gratuitatea runnerelor standard în repository-uri publice și pentru GitHub Pages. Pentru execuții facturabile în repository-uri private, bugetul de calcul inclus este 12 USD/lună (Free personal sau organizație), 18 USD (Pro/Team) și 300 USD (Enterprise Cloud). La 0,006 USD/minut Linux standard, echivalentul este 2.000, 3.000 și 50.000 minute. La 5 minute facturabile pe execuție: aproximativ 400, 600 și 10.000 execuții, presupunând întregul buget disponibil. Acestea nu sunt cote de publicări Pages; Free nu permite Pages din repository privat. Runner-ele mai mari pot fi facturate inclusiv în proiecte publice.

Exemplu ipotetic: build 90 s, deploy 90 s, notify 30 s = 5 minute rotunjite separat, dacă toate joburile sunt facturabile. Un PR deschis, două corecturi și merge pot declanșa până la cinci execuții, înainte de comasare. În repository-ul public al atelierului, runner-ele standard nu consumă bugetul lunar de calcul. Duratele nu sunt măsurate; verificați fila Actions și Usage. Folosiți previzualizarea locală pentru schimbări mici și grupați corecturile. Nu așteptați publicarea fiecărui participant.

Surse:
- https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits
- https://docs.github.com/en/billing/concepts/product-billing/github-actions
- https://docs.github.com/en/billing/reference/actions-runner-pricing
- https://docs.github.com/en/actions/how-tos/monitor-workflows/view-job-execution-time
-->

---

<!-- section: 08 / Resurse educaționale; layout: cards -->
# Ce ați pune pe un asemenea site?

GitHub Pages poate completa platforma Moodle, dar nu o înlocuiește.

## Pentru studenți
Ghiduri de practică, instrucțiuni, modele de fișe necompletate și prezentări de curs.

## Pentru mentori
Proiecte de lecție fictive, grile de evaluare și modele adaptabile.

## Pentru colegi
Activități diferențiate, idei de predare și resurse cu licență deschisă.

> Notele, datele elevilor și portofoliile individuale rămân în sisteme instituționale autorizate.

<!-- notes
Explicați rolul complementar față de Moodle. Moodle gestionează activitățile, evaluarea și accesul participanților; Pages este potrivit pentru distribuirea resurselor deschise. O resursă publică nu este automat OER: contează domeniul public sau licența deschisă care permite utilizarea, adaptarea și redistribuirea. Nu publicați lucrări ale studenților fără drepturi și acorduri corespunzătoare.

Surse:
- https://www.unesco.org/en/legal-affairs/recommendation-open-educational-resources-oer
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
- https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
-->

---

<!-- section: 09 / Rezervă · 12:25–12:35; layout: activity -->
# Să pregătim o activitate pentru viitorii profesori.

Dacă avem timp, folosim AI. Putem lucra și fără el.

## O cerere posibilă pentru AI
Propune o activitate de 15 minute pentru un seminar DPPD despre evaluarea formativă. Studenții vor analiza un caz fictiv și vor formula feedback util. Include sarcina, criteriile de reușită și o întrebare de reflecție. Nu inventa surse.

## Ce facem noi
1. Alegem obiectivul.
2. Scriem o variantă.
3. Verificăm și adaptăm.
4. Salvăm modificarea.

> Adaptați tema la disciplina dumneavoastră.

<!-- notes
Alocați 2 minute formulării obiectivului, 3 minute propunerii, 3 minute verificării și 2 minute consemnării modificărilor și a contribuției AI. Folosiți Copilot, dacă este activat, sau un instrument aprobat de instituție. Nu utilizați situații care permit identificarea persoanelor implicate. Dacă grupul este în urmă, folosiți aceste zece minute pentru exercițiul 2.

Surse:
- https://doi.org/10.1007/BF00138871
- https://doi.org/10.1080/0969595980050102
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
-->

---

<!-- section: 09 / Calitatea materialului; layout: cards -->
# Ce verificăm înainte de a folosi materialul?

O fișă de autoevaluare pentru un material realizat cu sau fără AI.

## Obiectiv
Sarcina îi ajută pe studenți să atingă rezultatul propus?

## Corectitudine
Informațiile și sursele au fost verificate?

## Accesibilitate
Instrucțiunile, titlurile și linkurile sunt clare pentru toți?

## Responsabilitate
Avem dreptul să publicăm? Am protejat datele? Am menționat rolul AI?

> Dacă mai sunt lucruri de verificat, păstrăm materialul în lucru.

<!-- notes
Ștergerea unei informații din versiunea curentă nu o elimină automat din istoricul Git. Evitați datele personale, mai ales ale minorilor, materialele neautorizate și prompturile confidențiale. Verificați normele instituției.

Surse:
- https://www.tudublin.ie/explore/about-the-university/academic-affairs/teaching-and-learning/guidance/curriculum-design/constructive-alignment/
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
- https://www.unesco.org/en/legal-affairs/recommendation-open-educational-resources-oer
-->

---

<!-- section: 10 / Proiecte pentru acasă · 12:35–12:45; layout: cards -->
# Cu ce proiect ați continua de luni?

Alegeți un proiect potrivit activității dumneavoastră.

## P1 · Portofoliu
Proiect de lecție, fișă și jurnal reflexiv.

## P2 · Ghid online
Un mic site cu resurse și modele pentru practică.

## P3 · Revizuire colegială
Doi formatori revizuiesc împreună o rubrică.

## P4 · Activitate cu AI
O propunere verificată și adaptată pedagogic.

> [Proiecte pentru acasă](../../04-proiecte-acasa/README.md) · Bonus P5: o prezentare HTML proprie. Lucrați în ritmul dumneavoastră.

<!-- notes
Proiectele sunt activități opționale de aprofundare, nu cerințe oficiale ale CDA sau DPPD. Puteți acorda 7–14 zile, dacă doriți un termen informal. Nu cereți portofolii publice cu date reale.
-->

---

<!-- section: 10 / Proiecte pentru acasă; layout: compare -->
# P1 și P2: resurse pe care le putem refolosi

Proiecte individuale, pornind de la activitatea didactică obișnuită.

## P1 · [Portofoliu](../../04-proiecte-acasa/p1-portofoliu.md)
**2–3 ore**

O descriere, un proiect de lecție, o fișă și o reflecție. Păstrăm cel puțin trei versiuni, cu explicații.

## P2 · [Ghid online](../../04-proiecte-acasa/p2-ghid-online.md)
**2–4 ore**

Un ghid public cu obiectivele practicii, două resurse sau modele necompletate, linkuri verificate și cel puțin o revizuire.

> Rezultat: linkul proiectului, adresa site-ului (dacă există) și o scurtă reflecție.

<!-- notes
P1: date fictive și materiale autorizate; proiect privat dacă este necesar. P2: site public, conținut destinat oricui. Întrebare: ce schimbare a fost importantă pedagogic și de ce?
-->

---

<!-- section: 10 / Proiecte pentru acasă; layout: compare -->
# P3 și P4: cum explicăm alegerile noastre?

Un exercițiu de colaborare sau de utilizare responsabilă a inteligenței artificiale.

## P3 · [Colaborare](../../04-proiecte-acasa/p3-revizuire-colegiala.md)
**2–3 ore**

Doi colegi formulează cel puțin două sugestii și analizează un pull request. Explică ce au acceptat și de ce.

## P4 · [AI](../../04-proiecte-acasa/p4-activitate-ai.md)
**2–4 ore**

Păstrați prima variantă, apoi versiunea verificată. Consemnați contribuția AI, sursele și motivele modificărilor.

> Rezultat: exemple de revizuire și cinci propoziții despre ce ați învățat.

<!-- notes
P3: rubrică fictivă, feedbackul vizează sarcina. P4: păstrați promptul numai dacă nu este confidențial. Indicați eventualele erori ale instrumentului AI și corecturile efectuate. Dacă AI nu este autorizat, alegeți P1, P2, P3 sau P5.

Surse:
- https://doi.org/10.1080/0969595980050102
- https://doi.org/10.3102/003465430298487
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
-->

---

<!-- section: 10 / Proiect bonus; layout: activity -->
# P5: prezentarea unei teme de seminar

Folosiți chiar acest proiect ca șablon pentru o prezentare de 5–8 slide-uri.

## Ce realizăm
1. O prezentare în `slide-uri.md`.
2. Un obiectiv de învățare și o activitate.
3. O întrebare de reflecție și surse verificate.
4. Cel puțin o revizuire argumentată în Git.

## Ce prezentăm la final
- Linkul site-ului, dacă poate fi publicat.
- Linkul versiunii din Git.
- O scurtă explicație a modificării.

> [Proiect P5: prezentare HTML](../../04-proiecte-acasa/p5-prezentare-html.md). Nu este nevoie de programare.

<!-- notes
Prezentați P5 ca proiect opțional. Participanții pot folosi un fișier Markdown scurt, preluând și adaptând exemplele. Solicitați păstrarea surselor și verificarea lizibilității pe ecrane mici. Dacă Pages este activat prin Actions, participanții pot trimite un pull request pentru a verifica prezentarea înainte de merge. O resursă cu prea mult text pe slide nu devine mai bună doar pentru că este HTML.
-->

---

<!-- section: 10 / Autoevaluare; layout: table -->
# Cum știm dacă ne-a fost util proiectul?

Grilă orientativă de autoevaluare, nu o notă oficială.

| Criteriu | Pondere |
| --- | ---: |
| Relevanță didactică — scop, activități, evaluare | 30% |
| Evoluția materialului — versiuni motivate și reflecție | 25% |
| Colaborare și transparență — sugestii, decizii, rolul AI | 20% |
| Calitate și accesibilitate — structură, linkuri, text alternativ | 15% |
| Drepturi și confidențialitate — surse, permisiuni, date | 10% |

> Respectarea confidențialității și a drepturilor este o condiție de publicare.

<!-- notes
Ponderile sunt orientative. Nu evaluați proiectul exclusiv în funcție de numărul de commit-uri. Întrebați dacă materialul are valoare pedagogică și dacă revizuirile sunt justificate. Nu solicitați partajarea proiectelor private pe canale neaprobate.

Surse:
- https://www.tudublin.ie/explore/about-the-university/academic-affairs/teaching-and-learning/guidance/curriculum-design/constructive-alignment/
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
- https://www.unesco.org/en/legal-affairs/recommendation-open-educational-resources-oer
-->

---

<!-- section: 10 / Resurse; layout: cards -->
# Unde continuăm să învățăm?

Cursurile oficiale GitHub Skills rămân disponibile pentru aprofundare, în ritm propriu.

## [Introduction to GitHub](https://github.com/skills/introduction-to-github)
Repository, ramură, commit și pull request.

## [Communicate using Markdown](https://github.com/skills/communicate-using-markdown)
Titluri, liste, linkuri, imagini și formatare.

## [GitHub Pages](https://github.com/skills/github-pages)
O pagină web și un blog demonstrativ.

> [Catalogul GitHub Skills](https://learn.github.com/skills) · [GitHub Education](https://github.com/settings/education/benefits) · [Bibliografia atelierului](../../05-resurse/bibliografie.md).

<!-- notes
Fiecare exercițiu GitHub Skills are un proiect propriu și instrucțiuni automate. Urmați README-ul oficial; verificați Actions dacă nu apare următorul pas. Nu este necesar abonamentul Copilot. Am acordat prioritate exercițiilor atelierului pentru a reduce timpul de configurare.

Surse:
- https://learn.github.com/skills
- https://github.com/skills/introduction-to-github
- https://github.com/skills/communicate-using-markdown
- https://github.com/skills/github-pages
- https://github.com/settings/education/benefits
- https://docs.github.com/en/copilot/get-started/plans
- https://git-scm.com/book/en/v2/Getting-Started-A-Short-History-of-Git.html
- https://huggingface.co/docs/hub/main/en/index
-->

---

<!-- section: 10 / Concluzii; layout: quote -->
# Nu învățăm doar să folosim GitHub.

Învățăm să păstrăm și să înțelegem etapele prin care a trecut un material didactic.

AI ne poate ajuta să scriem mai repede.

**Dar valoarea unui material se vede în felul în care îl gândim, îl verificăm și îl revizuim.**

> Ce material ați vrea să dezvoltați altfel, de luni?

Adrian Marinescu · ETAMADE · [adrian@etamade.com](mailto:adrian@etamade.com)

<!-- notes
12:43–12:45. Solicitați un bilet de ieșire (exit ticket): un lucru învățat, o utilizare concretă și o întrebare rămasă. Mulțumiți publicului și organizatorilor. Reamintiți participanților că pot consulta ulterior materialele pe site sau în repository.

Surse:
- https://cda.uvt.ro/conferinta-cda-2026/
-->

---

<!-- section: Anexă / Bibliografie; layout: cards -->
# Repere pedagogice pentru aprofundare

Sursele susțin ideile pedagogice, nu demonstrează eficiența GitHub în sine.

## [Biggs (1996)](https://doi.org/10.1007/BF00138871)
Alinierea constructivă.

## [Black & Wiliam (1998)](https://doi.org/10.1080/0969595980050102)
Evaluarea formativă.

## [Hattie & Timperley (2007)](https://doi.org/10.3102/003465430298487)
Rolul feedbackului.

## [DigCompEdu](https://joint-research-centre.ec.europa.eu/digcompedu_en)
Competențe digitale ale educatorilor.

## [UNESCO (2019)](https://www.unesco.org/en/legal-affairs/recommendation-open-educational-resources-oer)
Resurse educaționale deschise.

## [UVT / DPPD](https://uvt.ro/educatie/studii-la-uvt/formarea-cadrelor-didactice/)
Formarea cadrelor didactice.

<!-- notes
Pentru aprofundare, consultați bibliografia completă din repository. Exemplele GitHub sunt aplicații didactice propuse pentru atelier, nu rezultate ale unor studii privind eficiența GitHub.

Surse:
- https://doi.org/10.1007/BF00138871
- https://doi.org/10.1080/0969595980050102
- https://doi.org/10.3102/003465430298487
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
- https://www.unesco.org/en/legal-affairs/recommendation-open-educational-resources-oer
- https://uvt.ro/educatie/studii-la-uvt/formarea-cadrelor-didactice/
-->

---

<!-- section: Anexă / Formator; layout: cards -->
# Dacă întâmpinăm dificultăți tehnice

Plan de rezervă: acordăm prioritate înțelegerii procesului.

## Cont / autentificare
Lucrați alături de un coleg, fără să partajați parola.

## GitHub / PR
Urmăriți demonstrația formatorului și discutați feedbackul direct.

## Pages
Consultați un site deja publicat. Dacă previzualizarea nu pornește, verificați propunerea în GitHub.

## Internet indisponibil
Deschideți varianta locală a prezentării și comparați fișiere Markdown.

> [Ghid pentru formator](../../organizare/README.md). La 12:35 trecem la concluzii.

<!-- notes
Înainte de conferință, verificați Wi-Fi, proiectorul, linkurile, contul de test și Pages. Păstrați copia locală a proiectului și exportul HTML offline. Dacă GitHub nu funcționează, demonstrați compararea a două variante în fișiere locale. Varianta offline nu publică modificări în GitHub.

Surse:
- https://github.com/skills/introduction-to-github
- https://github.com/skills/communicate-using-markdown
- https://github.com/skills/github-pages
- https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
-->
