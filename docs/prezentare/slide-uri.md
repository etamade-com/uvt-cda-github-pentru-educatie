<!-- section: CDA 2026 · UVT; layout: cover -->
# Introducere în utilizarea GitHub pentru educație

Cum construim, revizuim și transmitem mai departe materialele didactice?

**Adrian Marinescu**

Senior Software Engineer și AI Ambassador · Fondator ETAMADE

5 decembrie 2026 · 10:15–12:45

> O prezentare care este ea însăși un material didactic versionat.

<!-- notes
Licență pentru materialul didactic original: CC BY 4.0, https://creativecommons.org/licenses/by/4.0/. Autor: Adrian Marinescu (ETAMADE). Sursa: https://github.com/etamade-com/uvt-cda-github-pentru-educatie. La reutilizare, indicați modificările; siglele și materialele terților sunt excluse.

Bună dimineața! Eu vin din lumea dezvoltării software, dumneavoastră din lumea formării profesorilor. Nu suntem aici să învățăm programare, ci să vedem ce putem împrumuta din felul în care informaticienii își organizează munca. Spuneți publicului că prezentarea este deschisă în browser, iar spre final veți dezvălui cum este construită și cum o putem modifica.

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
- Ce a învățat din feedback?

> Dacă vedem doar rezultatul, ce pierdem din povestea învățării?

<!-- notes
Ridicați mâna dacă vă sună cunoscut. Cereți un exemplu din practică pedagogică, din elaborarea unei fișe sau a unei lucrări. Nu criticați Word: unele instrumente au deja istoric al versiunilor. Problema apare când fișierele separate împrăștie contextul prin e-mailuri și conversații. Git este deosebit de util când avem un întreg proiect și fișiere text, nu pentru compararea vizuală a fișierelor Word.
-->

---

<!-- section: 01 / De ce Git?; layout: steps -->
# Un proiect de lecție nu se naște perfect.

De la prima idee la lecția predată, studentul revine asupra alegerilor sale.

## Proiectează
Formulează obiectivele și alege activitățile.

## Primește feedback
Mentorul observă ce nu se leagă încă.

## Revizuiește
Studentul schimbă materialul și explică de ce.

## Reflectează
După lecție, notează ce ar face diferit.

> Cum putem păstra urmele fiecărei etape, fără zeci de fișiere?

<!-- notes
Acesta este firul roșu al atelierului. Întrebați cine folosește jurnalul reflexiv, portofoliul și feedbackul mentorului. Conectați cu DigCompEdu: 1.3, practica reflexivă, și 4.3, feedback și planificare. Nu schimbăm pedagogia printr-o aplicație, ci facem loc pentru documentarea revizuirilor.

Surse:
- https://uvt.ro/educatie/studii-la-uvt/formarea-cadrelor-didactice/
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
- https://doi.org/10.1080/0969595980050102
-->

---

<!-- section: 01 / De ce Git?; layout: cards -->
# Ce legătură are GitHub cu DPPD?

Pornim de la competențele viitorilor profesori, nu de la funcțiile unei platforme.

## Proiectare didactică
Păstrăm variantele unui proiect de lecție, ale unei fișe sau ale unei rubrici.

## Mentorat și reflecție
Discutăm o modificare concretă, apoi urmărim felul în care a fost aplicată.

## Resurse și colaborare
Adaptăm materiale împreună cu alți profesori, pentru contexte diferite.

> Astăzi încercăm toate acestea direct în browser, fără programare.

<!-- notes
Conectați cu formarea psihopedagogică UVT: proiectarea, organizarea și evaluarea activităților instructiv-educative, utilizarea tehnologiilor digitale și diferențierea. Exemplele sunt propuneri didactice, nu cerințe DPPD. Legați de CDA: AI poate crea materiale, evaluarea și etica le validează, iar Git ajută la urmărirea dezvoltării lor.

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
| 10:15–10:45 | De ce Git? DPPD, Education și AI |
| 10:45–11:00 | Cont GitHub și propria copie a proiectului |
| 11:00–11:20 | Prima modificare în Markdown și commit |
| 11:20–11:45 | Propunere de revizuire, PR și feedback |
| 11:45–11:50 | Pauză |
| 11:50–12:05 | Bonus: PDF → Markdown → AI |
| 12:05–12:25 | GitHub Pages și prezentări HTML (demonstrație) |
| 12:25–12:35 | Rezervă / mini-proiect cu AI |
| 12:35–12:45 | Proiecte pentru acasă, concluzii |

> Prioritatea: propria copie, un commit și o propunere discutată. Skills rămâne pentru aprofundare.

<!-- notes
La 12:45 ne dorim ca participanții să înțeleagă un repository, un commit și un pull request. Nu urmărim finalizarea mecanică a trei cursuri. Perechi: cel puțin șase. Pages și editarea prezentării pot fi demonstrate de formator dacă timpul este limitat.

Surse:
- https://cda.uvt.ro/conferinta-cda-2026/
- https://github.com/skills/introduction-to-github
- https://github.com/skills/communicate-using-markdown
- https://github.com/skills/github-pages
-->

---

<!-- section: 02 / Istoria Git; layout: steps -->
# Cum a apărut Git?

Linus Torvalds avea nevoie de un mod rapid de a reuni contribuțiile la Linux.

## 1991–2002
**Modificări prin e-mail**

Dezvoltatorii trimiteau fișiere cu modificări (patch-uri).

## 2002–2005
**BitKeeper**

Proiectul Linux folosea un sistem de versionare distribuit, proprietar.

## 2005
**Git**

Torvalds începe să dezvolte o soluție proprie, rapidă și distribuită.

> Mai mulți oameni pot lucra separat, fără să piardă istoricul comun.

<!-- notes
Linux este nucleul unui sistem de operare, iar Torvalds este inițiatorul lui. Git nu este primul sistem de control al versiunilor. Când utilizarea gratuită a BitKeeper a fost retrasă pentru comunitatea Linux, proiectul a avut nevoie de o alternativă. Un exemplu apropiat: zece mentori care propun modificări la aceeași rubrică de practică.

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
Găzduiește proiecte Git și ne oferă un loc comun pentru colaborare, feedback și publicare.

> GitLab, Bitbucket și Codeberg folosesc aceeași tehnologie Git. Alegem GitHub pentru Education, Skills și Pages.

<!-- notes
Git este open source; GitHub este un serviciu online. Nu confundați tehnologia cu platforma. Word și Google Docs au propriile funcții de istoric. Git oferă istoric pentru un întreg proiect, ramuri și un proces de revizuire pentru mai multe fișiere.

Surse:
- https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F
- https://about.gitlab.com/
- https://bitbucket.org/product
- https://codeberg.org/
- https://learn.github.com/skills
-->

---

<!-- section: 02 / Concepte; layout: steps -->
# Un commit: o fotografie a proiectului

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

> Git păstrează starea proiectului, mesajul modificării și legătura cu versiunea anterioară.

<!-- notes
Un commit este o stare coerentă a proiectului. Git identifică obiectele prin hash-uri și reutilizează conținutul identic. Un repository poate conține Word sau PowerPoint, însă diferențele textuale în Markdown sunt mult mai ușor de inspectat.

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
Exemplul este fictiv. Întrebați ce s-a schimbat pedagogic. Prima variantă este vagă, a doua precizează comportamentul și criteriul. Următorul pas: o activitate de sortare și evaluare printr-o sarcină similară. Biggs (1996): alinierea constructivă. Git face modificarea vizibilă, nu judecă automat calitatea obiectivului.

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
Dosarul comun.

## Branch
O variantă de lucru.

## Commit
O etapă salvată.

## Pull request
O propunere de revizuire.

## Merge
Integrarea propunerii.

> Issue = o observație, o întrebare sau o sarcină de rezolvat. Putem testa o schimbare fără să stricăm varianta de bază.

<!-- notes
Păstrați termenii englezi pentru ca participanții să îi recunoască în interfață. Branch este o ramură de lucru; main este ramura principală. PR propune integrarea și permite comentarii pe modificări. Merge integrează. Issue este un subiect de lucru separat. Un conflict trebuie rezolvat de oameni, nu prin aprobare automată.

Surse:
- https://github.com/skills/introduction-to-github
- https://docs.github.com/en/pull-requests/reference/pull-request-reviews
-->

---

<!-- section: 02 / Concepte; layout: cards -->
# Git, inteligență artificială și blockchain

Trei domenii diferite, o preocupare comună: integritatea și urmărirea schimbărilor.

## Git
Identificăm versiuni prin amprente digitale (hash-uri) și legături între ele.

## Inteligență artificială
Versionăm date, cod și modele pentru a documenta experimentele. Exemplu: [Hugging Face](https://huggingface.co/docs/hub/index).

## Blockchain
Blocurile sunt legate prin hash-uri; consensul validează registrul în sisteme precum Bitcoin.

> Git nu este blockchain și nu stă la baza algoritmilor AI. Istoricul Git poate fi și rescris.

<!-- notes
Explicați principiile comune fără a sugera o filiație istorică sau tehnică falsă. Hugging Face Hub utilizează repository-uri bazate pe Git pentru modele și date. În Git nu avem consens blockchain. Exemplu universitar: păstrăm versiunea unei fișe generate cu AI și pe cea verificată de profesor.

Surse:
- https://git-scm.com/book/en/v2/Getting-Started-What-is-Git%3F
- https://huggingface.co/docs/hub/main/en/index
- https://developer.bitcoin.org/reference/block_chain.html
-->

---

<!-- section: 02 / Pedagogie; layout: compare -->
# Putem urmări învățarea, nu doar produsul?

Un portofoliu didactic poate include dovezi ale progresului și reflecții asupra acestuia.

## Portofoliul
Ce a realizat studentul?

Proiectul de lecție, fișele de lucru, resursele, reflecția după practică.

## Istoricul
Cum a ajuns aici?

Ce a propus, ce feedback a primit, ce a revizuit și de ce.

> Numărul de commit-uri nu măsoară calitatea învățării și nu dovedește autoratul.

<!-- notes
UVT prevede portofoliul didactic la absolvirea programului de formare psihopedagogică. GitHub nu este obligatoriu și nu înlocuiește regulamentele. Propuneți-l pentru componente textuale, demonstrative sau private, doar cu acordul instituției. Git nu dovedește identitatea, autenticitatea, calitatea predării sau absența AI. Combinați portofoliul cu reflecție, dialog și observare.

Surse:
- https://uvt.ro/educatie/studii-la-uvt/formarea-cadrelor-didactice/
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
- https://doi.org/10.1080/0969595980050102
-->

---

<!-- section: 03 / GitHub Education; layout: compare -->
# Ce avantaje avem cu un cont academic?

Profesorii și studenții se pot verifica prin GitHub Education, pe trasee distincte.

## Cadre didactice
Adăugați adresa instituțională și solicitați verificarea. Profesorii eligibili pot primi Copilot Pro gratuit.

[Solicitați beneficiile academice](https://github.com/settings/education/benefits)

## Studenți
Studenții verificați au acces la oferte pentru educație și la Copilot Student.

[Student Developer Pack](https://education.github.com/pack)

> Verificarea poate dura câteva zile. Astăzi lucrăm și cu un cont gratuit.

<!-- notes
Solicitați verificarea după atelier, ca profesor, nu student. GitHub poate cere documente de afiliere. Nu promiteți aprobarea doar pentru că există un e-mail academic și nu colectați acte de la participanți. Student Developer Pack este destinat studenților eligibili.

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

Un asistent AI care poate propune texte, explica Markdown și ajuta la construirea unei pagini web.

## Copilot Pro
**1.000**

credite AI de bază / lună

## Copilot Max
**10.000**

credite AI de bază / lună

> 10.000 nu reprezintă un beneficiu academic garantat. Verificați limita din cont. [Planurile Copilot](https://docs.github.com/en/copilot/get-started/plans), reper: 1 decembrie 2026.

<!-- notes
Profesorii verificați eligibili pot activa Copilot Pro gratuit. Studenții au Copilot Student, cu condiții proprii. Valorile sunt alocațiile de bază din documentația consultată pentru prezentarea inițială, la 1 decembrie 2026; planurile și alocațiile pot varia. Nu faceți activarea obligatorie pentru exerciții.

Surse:
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-teachers-and-os-maintainers
- https://docs.github.com/en/copilot/how-tos/copilot-on-github/set-up-copilot/enable-copilot/set-up-for-students
- https://docs.github.com/en/copilot/get-started/plans
-->

---

<!-- section: 03 / Copilot; layout: steps -->
# Profesorul decide. AI propune.

Exemplu: pregătim o activitate pentru seminarul de pedagogie despre evaluarea formativă.

## Stabilim scopul
Ce ar trebui să învețe studenții?

## Cerem o propunere
O situație de clasă și sarcini de analiză.

## Verificăm
Este relevantă, corectă și potrivită nivelului?

## Revizuim
Adaptăm textul și consemnăm ce am schimbat.

> Nu introducem date despre elevi sau studenți în instrumente AI neautorizate.

<!-- notes
Conectați cu temele CDA despre GenAI, evaluare și etică. Comparați versiunea generată și cea revizuită. Este un exemplu de transparență, nu un detector de AI. Profesorul verifică sursele, obiectivul și activitatea.

Surse:
- https://cda.uvt.ro/conferinta-cda-2026/
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
- https://www.tudublin.ie/explore/about-the-university/academic-affairs/teaching-and-learning/guidance/curriculum-design/constructive-alignment/
-->

---

<!-- section: 04 / Lucru practic · 10:45–11:00; layout: activity -->
# Să trecem la treabă!

Avem nevoie doar de browser și de un cont GitHub.

## Pregătire
1. Intrați pe [github.com](https://github.com/) și autentificați-vă.
2. Verificați adresa de e-mail, dacă este necesar.
3. Deschideți [repository-ul atelierului](../../README.md).

## Lucrăm cu grijă
- Folosim numai exemple fictive.
- Nu partajăm parole.
- Dacă ne blocăm, urmărim demonstrația colegului.

> Contul Education și Copilot nu sunt necesare pentru acest atelier.

<!-- notes
10:45–11:00. Acordați timp pentru autentificare și 2FA dacă este necesar. Verificarea Education rămâne după atelier. Explicați public/privat. Dacă cineva nu poate intra, urmărește ecranul colegului și încearcă ulterior din contul propriu.
-->

---

<!-- section: 04 / Lucru practic · 10:45–11:00; layout: activity -->
# Fiecare cu propriul dosar digital

Pornim de la același șablon, dar modificările fiecăruia rămân în proiectul propriu.

## Ce facem acum
1. Pe repository-ul atelierului: **Use this template**.
2. **Create a new repository** și alegeți contul propriu.
3. Nume: `atelier-github-educatie`.
4. Alegeți vizibilitatea și creați proiectul.

## Punct de control
- [ ] Vă vedeți numele lângă proiect.
- [ ] Găsiți `README.md` și directoarele cu exerciții.
- [ ] Știți că nu modificați originalul.

> [Exercițiul 0: pregătim spațiul de lucru](../../02-exercitii/00-pregatire.md). Publicăm doar date fictive.

<!-- notes
Demonstrați opțiunea Template repository pe proiectul formatorului. Participanții nu trebuie să creeze fork. Recomandați proiect public doar dacă sunt confortabili cu vizibilitatea activității și folosesc exemple fictive. În privat, primele exerciții funcționează, însă Pages gratuit poate să nu fie disponibil. Sursa: https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template
-->

---

<!-- section: 05 / Markdown; layout: code -->
# Cum scriem un material ușor de revizuit?

Markdown este un format text simplu. Marcăm titlurile, listele și linkurile; browserul le afișează.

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
11:00. Arătați Preview în editorul GitHub. Markdown nu înlocuiește Word pentru tabele complexe sau proiecte de lecție cu aspect fix. Este potrivit pentru instrucțiuni, fișe scurte, resurse web, reflecții și comentarii. Folosiți titluri ierarhice, linkuri descriptive și text alternativ.

Surse:
- https://github.com/skills/communicate-using-markdown
- https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax
-->

---

<!-- section: 05 / Exercițiul 1 · 11:00–11:20; layout: activity -->
# Prima modificare: o fișă de seminar

Lucrăm pe o fișă de evaluare formativă, nu pe un fișier tehnic.

## Pașii
1. Deschideți `03-modele-didactice/fisa-seminar.md`.
2. Apăsați creionul și reformulați obiectivul.
3. Adăugați o sarcină sau un criteriu de reușită.
4. Verificați prin **Preview**.
5. **Commit changes** și explicați modificarea.

## Punct de control
- [ ] Un fișier Markdown modificat.
- [ ] Un commit cu mesaj clar.
- [ ] Ați deschis **History** și ați văzut diferențele.

> [Urmați instrucțiunile exercițiului 1](../../02-exercitii/01-prima-modificare.md).

<!-- notes
5 minute demonstrație, 10 minute individual, 5 minute verificare. Modelul este fictiv. Sugestia de obiectiv din exercițiu este observabilă, dar participanții o pot adapta. Arătați exact unde găsesc istoricul, fără a le cere să învețe comenzi Git.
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

Spune ce s-a schimbat și ne trimite la o decizie didactică.

> Cum ați descrie modificarea unei fișe de lucru pentru elevi cu ritmuri diferite?

<!-- notes
Folosiți slide-ul în momentul primului commit. Exemple: Reformulează obiectivul lecției; Adaugă o variantă cu sprijin vizual; Actualizează bibliografia. Nu impuneți convenții de commit din software.
-->

---

<!-- section: 05 / Markdown și pedagogie; layout: code -->
# De la obiectiv la activitate și evaluare

Un exemplu de fișă pentru seminarul de pedagogie, în spiritul alinierii constructive.

```markdown
# Evaluarea formativă
## Obiectiv
- Studenții formulează feedback aplicabil.
## Activitate
1. Analizați un caz fictiv.
2. Rescrieți feedbackul în perechi.
## Evaluare
- [ ] Argumentați o modificare.
```

## Ce verificăm?
Obiectivul descrie ce va face studentul. Activitatea îl pregătește pentru asta. Evaluarea cere o dovadă relevantă.

> Biggs (1996) — alinierea constructivă.

<!-- notes
Structura tehnică nu este scopul în sine. Cereți să propună o activitate sau un criteriu potrivit. Legați rezultatul așteptat, experiența de învățare și evaluarea.

Surse:
- https://doi.org/10.1007/BF00138871
- https://www.tudublin.ie/explore/about-the-university/academic-affairs/teaching-and-learning/guidance/curriculum-design/constructive-alignment/
-->

---

<!-- section: 06 / Exercițiul 2 · 11:20–11:45; layout: activity -->
# Revizuim un material împreună

Testăm o îmbunătățire într-o ramură de lucru, apoi o discutăm.

## Pașii
1. Creați o ramură: `revizuire-seminar`.
2. Modificați o sarcină în fișa de seminar.
3. Salvați un commit în ramura nouă.
4. Deschideți **Compare & pull request**.
5. Explicați propunerea; integrați-o prin **Merge** după discuție.

## Punct de control
- [ ] O propunere vizibilă în pull request.
- [ ] O observație de la coleg.
- [ ] O decizie argumentată: acceptare sau revizuire.

> [Exercițiul 2: revizuire colegială](../../02-exercitii/02-revizuire-colegiala.md). Dacă timpul nu permite, rămânem la PR.

<!-- notes
Demonstrați crearea ramurii și diferențele înainte de merge. Perechile pot discuta oral dacă accesul privat nu permite comentarii. Pentru repository public, comentați doar exemple fictive. Nu cereți să se acorde drepturi de scriere tuturor. Folosiți slide-ul următor pentru criteriile feedbackului.
-->

---

<!-- section: 06 / Lucru în perechi; layout: compare -->
# Feedbackul trebuie să poată fi folosit.

Un coleg prezintă, celălalt oferă o sugestie. Apoi schimbăm rolurile.

## Autorul
Arătați ce ați modificat.

Explicați ce ați vrut să obțineți și ce întrebare aveți.

## Colegul
Oferiți o sugestie concretă.

Ce este deja clar? Ce ați schimba? Comentați în PR, într-un issue sau oral.

> Fiecare primește o sugestie și decide cum o folosește. Black & Wiliam (1998); Hattie & Timperley (2007).

<!-- notes
Formați cel puțin șase perechi. Folosiți trei întrebări: unde vreau să ajung, cum progresez, care este următorul pas? Feedbackul vizează sarcina și criteriile, nu persoana. În proiect privat sau dacă accesul este blocat, discutați oral, apoi autorul consemnează sugestia.

Surse:
- https://docs.github.com/en/pull-requests/reference/pull-request-reviews
- https://doi.org/10.1080/0969595980050102
- https://doi.org/10.3102/003465430298487
- https://joint-research-centre.ec.europa.eu/scientific-activities/key-competences-lifelong-learning/digcompedu/digcompedu-framework_en
-->

---

<!-- section: 06 / Pauză · 11:45–11:50; layout: quote -->
# Ne revedem în cinci minute.

Ce avem până aici?

- Propriul proiect.
- O versiune salvată.
- O propunere și o sugestie de la coleg.

> Urmează două utilizări concrete: pregătim texte pentru AI și publicăm materiale pe web.

<!-- notes
Pauză. Ajutați participanții care doresc sprijin. Dacă grupul este în urmă, scurtați bonusul AI și demonstrați Pages doar pe proiectul formatorului.
-->

---

<!-- section: 07 / Bonus · PDF și AI · 11:50–12:05; layout: compare -->
# Un PDF scanat? Convertiți-l o singură dată.

Dacă folosim același articol în mai multe conversații, merită să păstrăm și o copie Markdown.

## Dacă PDF-ul este reprocesat
**PDF scanat**
- Sesiunea 1 → extragere / OCR
- Sesiunea 2 → extragere / OCR
- Sesiunea 3 → extragere / OCR

## O singură conversie
**PDF → OCR → `articol.md`**
- Sesiunea 1 → text Markdown
- Sesiunea 2 → text Markdown
- Sesiunea 3 → text Markdown

> Putem reduce procesarea imaginilor și consumul de tokeni; economia de credite depinde de serviciul AI.

<!-- notes
OCR = recunoașterea optică a caracterelor din imagini. PDF-urile cu text selectabil se pot extrage direct. Exemplu pentru DPPD: un articol scanat despre evaluarea formativă, utilizat pentru seminar, studiu de caz și fișă. OpenAI Responses API poate include text și imagini de pagină PDF. În Copilot costurile depind de model și de tokenii de intrare, ieșire și cache. Nu toate serviciile repetă OCR și nu promitem un procent de economie. Markdown consumă în continuare tokeni.

Surse:
- https://developers.openai.com/api/docs/guides/file-inputs
- https://docs.github.com/en/copilot/reference/copilot-billing/models-and-pricing
- https://docling-project.github.io/docling/reference/pipeline_options/
-->

---

<!-- section: 07 / Bonus · PDF și AI; layout: activity -->
# Cum pregătim un articol pentru AI?

Exemplu: un articol despre evaluarea formativă, pe care vrem să-l folosim la mai multe seminarii.

## Cerere pentru prima conversie
Transcrie documentul în Markdown. Nu rezuma și nu inventa text. Păstrează titlurile, tabelele simple și reperele de pagină. Marchează pasajele neclare cu [ilizibil].

## Ce facem apoi?
1. Verificăm diacriticele, citatele, paginile și tabelele.
2. Păstrăm PDF-ul și copia `.md`.
3. Refolosim copia sau doar pasajele necesare.

> [Ghidul și promptul complet](../../05-resurse/pdf-markdown-ai.md). Alternativă locală: [Docling](https://docling-project.github.io/docling/). Păstrăm PDF-ul pentru citare și figuri.

<!-- notes
Comparați fragmentul demonstrativ din repository cu o sursă fictivă. AI poate omite sau inventa pasaje, iar un document lung poate necesita conversie pe bucăți. Docling poate rula local, dar necesită instalare. Pentru analiza diagramelor trimitem pagina relevantă. Nu publicați conținut protejat fără drepturi sau date sensibile.

Surse:
- https://docling-project.github.io/docling/
- https://docling-project.github.io/docling/getting_started/quickstart/
- https://developers.openai.com/api/docs/guides/file-inputs
-->

---

<!-- section: 08 / GitHub Pages · 12:05–12:25; layout: steps -->
# Dintr-un dosar de lucru, o pagină web

Resursele pe care vrem să le facem publice pot deveni un site simplu.

## Repository
Materialele și versiunile lor, păstrate în Git.

## GitHub Pages
Publică fișierele statice din directorul `docs`.

## Pagina web
O adresă `github.io` pe care o putem distribui studenților.

> Un site Pages este, de regulă, public. Nu îl folosim pentru note, prezențe sau date personale.

<!-- notes
12:05. GitHub Pages publică site-uri statice, de exemplu HTML, CSS, JS sau Markdown cu un generator ori un renderer. Acest proiect folosește .nojekyll și un renderer local pentru a păstra Markdown ca sursă. Un repository privat nu garantează că site-ul este privat. Arătați site-ul demonstrativ deja publicat, dacă este disponibil.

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
3. **Settings → Pages → Deploy from a branch**.
4. Alegeți `main` / `docs`, apoi Save.
5. Deschideți adresa afișată după publicare.

## Verificăm
- [ ] O modificare salvată.
- [ ] Pagina apare la `/seminar/`.
- [ ] Nicio informație confidențială.

> [Exercițiul 3](../../02-exercitii/03-publicare-site.md) · [Ghid demonstrativ](../seminar/). Publicarea poate dura; nu așteptăm după fiecare proiect.

<!-- notes
Demonstrație prioritară, lucru individual dacă avem timp. În proiectul propriu, linkul seminarului este adresa Pages urmată de /seminar/. Dacă nu este posibilă publicarea, continuați cu editarea și previzualizarea pe GitHub. Nu faceți public un proiect real. Sursa: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
-->

---

<!-- section: 08 / Prezentări ca resurse didactice; layout: quote -->
# Chiar prezentarea pe care o vedeți este un exemplu.

Nu am nevoie de câte un PowerPoint nou la fiecare ediție a atelierului.

**Un fișier Markdown. Un site. Un istoric al modificărilor.**

Scriu conținutul ca text, Git păstrează versiunile, iar browserul îl afișează sub formă de diapozitive.

> Studenții primesc același link. Eu pot corecta materialul și pot explica ce am schimbat.

<!-- notes
Opriți-vă și dezvăluiți metoda. Deschideți butonul Sursă din prezentare, arătați textul Markdown al slide-ului curent, apoi explicați că aspectul este stabilit separat de HTML/CSS/JavaScript. Precizați că PPTX rămâne util când aspectul trebuie controlat foarte precis sau când folosim multe elemente vizuale complexe. Aceasta este o metodă complementară, nu o obligație.
-->

---

<!-- section: 08 / Prezentări ca resurse didactice; layout: steps -->
# Cum actualizăm un curs de la un semestru la altul?

O demonstrație de revizuire a prezentării: conținutul rămâne separat de aspect.

## Scriem
`slide-uri.md`

Titluri, liste și exemple în Markdown.

## Revizuim
Branch → pull request

Un coleg propune o îmbunătățire și o discutăm.

## Publicăm
Merge → GitHub Pages

Aceeași adresă afișează noua versiune după publicare.

> Încercați butonul **Sursă**: modificați local un exemplu, previzualizați-l, apoi salvați sursa în GitHub dacă doriți.

<!-- notes
Arătați întâi previzualizarea temporară (nu modifică repository-ul). Într-o copie de test, editați docs/prezentare/slide-uri.md în GitHub și salvați un commit. Deschideți History și arătați diferența. După redeploy, reîncărcați site-ul. Nu promiteți actualizare instantanee. Pentru o resursă utilizată la evaluare, puteți păstra o versiune prin tag/release și link către commit; linkul Pages curent nu reprezintă automat o versiune fixă. Notes din Markdown sunt publice dacă Pages este public.
-->

---

<!-- section: 08 / Resurse educaționale; layout: cards -->
# Ce ați pune pe un asemenea site?

GitHub Pages completează un LMS precum Moodle; nu îl înlocuiește.

## Pentru studenți
Ghiduri de practică, instrucțiuni, fișe goale și prezentări de curs.

## Pentru mentori
Proiecte de lecție fictive, rubrici și modele adaptabile.

## Pentru colegi
Activități diferențiate, idei de predare și resurse cu licență deschisă.

> Notele, datele elevilor și portofoliile individuale rămân în sisteme instituționale autorizate.

<!-- notes
Conectați cu Moodle. Moodle gestionează activități, evaluare și acces, Pages este potrivit pentru resurse deschise. O resursă publică nu este automat OER: contează domeniul public sau licența deschisă care permite utilizarea, adaptarea și redistribuirea. Nu publicați lucrări ale studenților fără drepturi și acorduri corespunzătoare.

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
Propune o activitate de 15 minute pentru un seminar DPPD despre evaluarea formativă. Studenții vor analiza un caz fictiv și vor formula feedback util. Include sarcina, criterii de reușită și o întrebare de reflecție. Nu inventa surse.

## Ce facem noi
1. Alegem obiectivul.
2. Scriem o variantă.
3. Verificăm și adaptăm.
4. Salvăm modificarea.

> Schimbați tema cu una potrivită disciplinei dumneavoastră.

<!-- notes
2 min obiectiv, 3 min propunere, 3 min verificare, 2 min commit și notă de transparență. Copilot dacă este activ sau un instrument aprobat instituțional. Nu folosiți cazuri identificabile. Dacă grupul este în urmă, folosiți aceste zece minute pentru exercițiul 2.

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

> Dacă materialul nu este pregătit, rămâne în lucru. Nu îl publicăm.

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
Proiectele sunt propuneri, nu obligații oficiale ale CDA sau DPPD. Puteți acorda 7–14 zile, dacă doriți un termen informal. Nu cereți portofolii publice cu date reale.
-->

---

<!-- section: 10 / Proiecte pentru acasă; layout: compare -->
# P1 și P2: resurse pe care le putem refolosi

Proiecte individuale, pornind de la activitatea didactică obișnuită.

## P1 · [Portofoliu](../../04-proiecte-acasa/p1-portofoliu.md)
**2–3 ore**

Un README, un proiect de lecție, o fișă și o reflecție. Minimum trei commit-uri motivate și o sugestie de revizuire.

## P2 · [Ghid online](../../04-proiecte-acasa/p2-ghid-online.md)
**2–4 ore**

Un ghid public cu obiectivele practicii, două resurse sau modele goale, linkuri verificate și cel puțin o revizuire.

> Rezultat: linkul autorizat al proiectului, eventual adresa site-ului și o scurtă reflecție.

<!-- notes
P1: date fictive și materiale autorizate; proiect privat dacă este necesar. P2: site public, conținut destinat oricui. Întrebare: ce schimbare a fost importantă pedagogic și de ce?
-->

---

<!-- section: 10 / Proiecte pentru acasă; layout: compare -->
# P3 și P4: să facem vizibile deciziile

Un exercițiu de colaborare sau de utilizare responsabilă a inteligenței artificiale.

## P3 · [Colaborare](../../04-proiecte-acasa/p3-revizuire-colegiala.md)
**2–3 ore**

Doi colegi propun minimum două observații și revizuiesc un pull request. Explică ce au acceptat și de ce.

## P4 · [AI](../../04-proiecte-acasa/p4-activitate-ai.md)
**2–4 ore**

Păstrați prima variantă, apoi versiunea verificată. Notați contribuția AI, sursele și justificarea schimbărilor.

> Rezultat: exemple de revizuire și cinci propoziții despre ce ați învățat.

<!-- notes
P3: rubrică fictivă, feedbackul vizează sarcina. P4: păstrați promptul numai dacă nu este confidențial. Menționați unde a greșit AI și ce ați corectat. Dacă AI nu este autorizat, alegeți P1, P2, P3 sau P5.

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

## Ce predăm
- Linkul site-ului, dacă poate fi publicat.
- Linkul versiunii din Git.
- O scurtă explicație a modificării.

> [Proiect P5: prezentare HTML](../../04-proiecte-acasa/p5-prezentare-html.md). Nu este nevoie de programare.

<!-- notes
Prezentați P5 ca proiect opțional. Participanții pot porni de la un fișier Markdown scurt, copia exemplele și schimba conținutul. Cereți să păstreze sursele și să verifice pe ecran mic. O resursă cu prea mult text pe slide nu devine mai bună doar pentru că este HTML.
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
Ponderile sunt orientative. Nu punctați mecanic numărul de commit-uri. Întrebați dacă materialul are valoare pedagogică și dacă revizuirile sunt justificate. Nu solicitați partajarea proiectelor private pe canale neaprobate.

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
Fiecare Skills are propriul proiect și indicații automate. Urmați README-ul oficial; verificați Actions dacă nu apare următorul pas. Nu este necesar abonamentul Copilot. Am prioritizat exercițiile noastre în sală pentru a reduce timpul de configurare.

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

Învățăm să păstrăm povestea unui material didactic.

AI ne poate ajuta să scriem mai repede.

**Dar valoarea unui material se vede în felul în care îl gândim, îl verificăm și îl revizuim.**

> Ce material ați vrea să dezvoltați altfel, de luni?

Adrian Marinescu · ETAMADE · [adrian@etamade.com](mailto:adrian@etamade.com)

<!-- notes
12:43–12:45. Cereți un exit ticket: un lucru învățat, o utilizare concretă și o întrebare rămasă. Mulțumiți publicului și organizatorilor. Dacă doriți să reveniți la materiale, folosiți linkul site-ului sau repository-ul.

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
# Dacă ne împiedică tehnologia

Plan de rezervă: înțelegem procesul, nu urmărim finalizarea mecanică a tuturor pașilor.

## Cont / autentificare
Lucrați alături de un coleg, fără să partajați parola.

## GitHub / PR
Demonstrați în proiectul formatorului; discutați feedbackul oral.

## Pages
Arătați un site deja publicat. Continuați cu editarea.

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
