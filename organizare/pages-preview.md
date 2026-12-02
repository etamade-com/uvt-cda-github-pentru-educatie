# Previzualizări pentru pull request-uri

## Activare (o singură dată)

1. Creați un repository din șablon folosind **Use this template** sau integrați workflow-ul într-un proiect existent.
2. În Settings → Pages → Build and deployment, selectați **GitHub Actions**.
3. În Settings → Environments → github-pages, permiteți deployment-uri din ramura implicită. Nu este necesar un PAT sau o cheie de acces suplimentară.
4. În Actions, selectați workflow-ul **GitHub Pages — production and PR previews** și porniți-l manual din ramura implicită.

Versiunea oficială păstrează adresa existentă. Un PR #12 eligibil are preview la `/preview/pr-12/`, inclusiv `prezentare/` și `seminar/`. Fiecare publicare reconstruiește site-ul complet; nu este necesară ramura gh-pages. Aceasta ar dubla stocarea fără a oferi un avantaj în cazul unui deployment prin artefactul Pages.

## Comportament

- Push în ramura implicită: publicarea versiunii oficiale și regenerarea preview-urilor active.
- Deschiderea, actualizarea sau redeschiderea unui PR din repository, fără statut de draft: preview actualizat.
- Închiderea, integrarea ori transformarea în draft: eliminarea preview-ului.
- Comentariu unic, actualizat de bot după publicarea reușită, cu linkuri și SHA.
- Linkurile de previzualizare către sursele GitHub indică SHA-ul PR-ului; editorul GitHub devine link de consultare a acelei versiuni.
- Previzualizările au noindex, nofollow și noarchive. Aceste metadate nu sunt control de acces.

## Limite de securitate

GitHub Pages servește preview-urile de pe aceeași origine cu producția. De aceea, workflow-ul folosește pull_request_target, dar execută exclusiv codul aprobat din ramura implicită. Nu face checkout al ramurii PR și nu execută comenzi din contribuții. Numai cele trei surse Markdown afișate pe site sunt preluate din SHA-ul PR-ului, ca date JSON, și interpretate de rendererul aprobat. HTML, CSS, JS, SVG, imagini și alte fișiere ale PR-ului nu sunt publicate. PR-urile din fork-uri și draft-urile nu primesc preview. Pentru modificări ale interfeței sau ale codului, folosiți testarea locală ori un mediu separat, cu altă origine web.

Preview-urile sunt publice. Nu introduceți date personale ori materiale confidențiale. Nu utilizați linkuri sau imagini externe nesigure. Modificările ghidurilor din afara docs sunt consultabile prin linkurile către SHA-ul PR-ului.

Workflow-ul este inclus în șablon și funcționează în orice repository creat din acesta. Proprietarul, numele repository-ului și ramura implicită sunt determinate automat din contextul GitHub Actions. Nu este necesară modificarea codului sau configurarea unui PAT. GitHub nu copiază setările Pages odată cu șablonul; fiecare proprietar trebuie să activeze GitHub Actions ca sursă Pages o singură dată. Disponibilitatea Pages depinde de plan și de vizibilitatea repository-ului.

## Verificare

- Deschideți două PR-uri cu modificări diferite în slide-uri; verificați că ambele linkuri sunt accesibile și site-ul oficial nu se schimbă.
- Adăugați un commit într-un PR; verificați actualizarea aceluiași comentariu și a preview-ului.
- Închideți un PR; verificați dispariția directorului și păstrarea celuilalt preview.
- Integrați un PR; verificați publicarea conținutului oficial și retragerea preview-ului.
- Verificați că un PR cu modificări JS/HTML nu poate publica acele fișiere și că un PR din fork nu primește preview.

Dacă publicarea eșuează, consultați Actions. Ultima versiune publicată rămâne disponibilă până la o publicare reușită. Pentru revenire la publicarea simplă, dezactivați workflow-ul și selectați Deploy from a branch, ramura implicită / docs.
