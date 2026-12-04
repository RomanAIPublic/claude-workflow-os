# Claude Workflow OS

![Un prompt îi spune lui Claude ce să facă. O procedură îi spune și cum.](assets/cover.png)

Un prompt îi spune lui Claude Code ce să facă. O procedură îi spune și cum: ce verifică întâi, ce pași urmează, ce caută
criticul și când se oprește să te întrebe.

Pachetul ăsta are 30 de proceduri scrise pentru Claude Code. Scrii o comandă, de exemplu `/wf-01-precision-bug-fix`,
iar Claude urmează procedura pentru acel fel de muncă: un bug, o funcție nouă, un hook pentru un video, o propunere
pentru un client.

## Ce primești

- **30 de proceduri** (workflow-uri): 12 pentru cod, 10 pentru creativ și video, 6 pentru clienți, 1 pentru
  automatizări și 1 care le îmbunătățește pe celelalte.
- **3 comenzi ajutătoare:**
  - `/wf-router` alege procedura potrivită și îți propune un plan;
  - `/wf-inventory` îți arată ce ai deja instalat în Claude Code;
  - `/wf-checkpoint` pregătește predarea sarcinii, când conversația se apropie de limită.
- **4 agenți:**
  - `architect` face planul și doar citește;
  - `builder` face doar ce ai aprobat;
  - `qa-critic` caută greșelile și doar citește;
  - `manager-reference` e opțional, fiindcă managerul e chiar conversația ta.
- **Regulile și o protecție:** un `CLAUDE.md`, 5 fișiere de reguli și un hook. Un hook e un mic script pe care Claude
  Code îl rulează înainte de o acțiune. Aici, el te întreabă înainte de orice modificare și refuză câteva comenzi care
  șterg ireversibil.
- **6 prompturi în română**, șabloane pentru plan și pentru raportul de verificare, o rubrică de scor și instalatorul.

## Cum lucrează

![Fiecare procedură: citește, face planul, te întreabă, construiește, testează, critică, raportează.](assets/cum-lucreaza.png)

Fiecare dintre cele 30 de proceduri are aceleași părți: misiunea, ce verifică la început, pașii în ordine, ce atacă
criticul, când e gata, ce livrează și raportul de la final.

Drumul e mereu același: **citește fără să schimbe nimic → face planul → te întreabă → construiește → testează → un
critic caută greșelile → raportează.** Până nu spui „da”, nu se schimbă nimic.

Procedurile pornesc doar când scrii tu comanda. Claude nu le pornește singur.

## Câți agenți lucrează

![L0 doar Claude, L1 plus o verificare, L2 plus builder și critic, L3 plus architect, builder și critic.](assets/niveluri.png)

Cât de grea e sarcina decide câți agenți lucrează. La o sarcină mică lucrează doar Claude. Echipa întreagă (architect,
builder, critic) intră doar la miză mare: securitate, arhitectură, lucruri care nu se pot da înapoi.

## Cele 30 de proceduri

![Catalogul celor 30 de proceduri, pe grupe.](assets/catalog.png)

Lista completă, cu nivelul și scopul fiecăreia: [`WORKFLOW_INDEX.md`](WORKFLOW_INDEX.md).

## Instalare

Ai nevoie de [Claude Code](https://code.claude.com/docs/en/overview) și de Python 3. Pachetul se instalează într-un
proiect: comenzile apar când deschizi Claude Code în folderul acelui proiect.

**1. Descarcă pachetul**, într-un folder în afara proiectului tău:

```bash
git clone https://github.com/Malakeye/claude-workflow-os.git
```

**2. Vezi ce s-ar copia.** Comanda asta nu schimbă nimic, doar afișează lista:

```bash
python3 claude-workflow-os/scripts/install.py --target /calea/catre/proiectul-tau
```

**3. Instalează.** Instalatorul cere confirmarea scrisă de mai jos și nu suprascrie niciun fișier:

```bash
python3 claude-workflow-os/scripts/install.py --target /calea/catre/proiectul-tau --apply --confirm I_APPROVE_INSTALL
```

**4. Deschide Claude Code în proiect** și pornește cu:

```bash
cd /calea/catre/proiectul-tau
claude
```

```text
/wf-inventory
/wf-router <ce vrei să faci, cu cuvintele tale>
```

### Ce se schimbă în proiectul tău

Instalatorul copiază 67 de fișiere: `CLAUDE.md`, `WORKFLOW_INDEX.md`, folderul `.claude/` (procedurile, agenții,
regulile, hook-ul, setările) și folderele `docs/`, `prompts/`, `templates/`.

Setările pornesc **modul strict**, doar în acest proiect:

- Claude pornește în modul plan: întâi propune, apoi face;
- te întreabă înainte de fiecare modificare de fișier și de fiecare comandă;
- modurile care sar peste întrebări („auto” și „bypass permissions”) sunt blocate;
- hook-ul refuză câteva comenzi care șterg ireversibil, de exemplu `rm -rf` sau `git reset --hard`. Nu le prinde pe
  toate: nu e o protecție completă.

E intenționat strict. Pot fi multe întrebări de aprobat.

### Dacă proiectul tău are deja `CLAUDE.md` sau `.claude/`

Instalatorul nu copiază nimic. Îți arată fiecare fișier în conflict, de exemplu `CONFLICT - skip CLAUDE.md`. Unești
fișierele de mână, apoi rulezi din nou pasul 3.

### Bine de știut

- Hook-ul are nevoie de `python3` în PATH. Fără el, hook-ul nu merge. Din Claude Code v2.1.295, o acțiune pe care
  hook-ul n-a putut-o verifica e blocată (`onFailure: block`). Versiunea ta: `claude --version`.
- Agent Teams (echipele de agenți care își scriu între ei) e o funcție experimentală. Pachetul nu o pornește.

## Primul test real

![/wf-router a citit indexul, a ales /wf-01-precision-bug-fix, a propus un plan și a cerut aprobarea.](assets/primul-test.png)

Am scris `/wf-router am un buton de login care nu face nimic la click`. Claude a citit indexul procedurilor, a ales
`/wf-01-precision-bug-fix`, a propus un plan și s-a oprit să ceară aprobarea.

## Ce e verificat și ce nu

**Verificat:**

- cele 4 verificări din pachet trec, rulate pe macOS pe 4 decembrie 2026:
  - `scripts/validate_pack.py`: setările, cele 33 de comenzi și cei 4 agenți;
  - `tests/test_guard.py`: hook-ul întreabă la modificări și refuză comenzile distructive încercate;
  - `tests/test_install.py`: instalatorul nu schimbă nimic fără confirmare și nu suprascrie;
  - `tests/test_score_quality.py`: rubrica nu dă scor fără dovezi;
- instalarea, de mână: într-un folder gol (67 de fișiere copiate) și într-un folder cu un `CLAUDE.md` existent
  (nu copiază nimic, arată conflictul);
- o rulare reală a lui `/wf-router` în Claude Code (secțiunea de mai sus).

**Neverificat:**

- niciuna dintre cele 30 de proceduri n-a fost dusă încă până la capăt pe o sarcină reală;
- nu există măsurători de timp, cost sau calitate. Rubrica din `docs/QUALITY_AND_BUDGET.md` e o propunere, nu un
  rezultat;
- Windows și Linux nu au fost încercate.

Dacă rulezi o procedură pe un proiect real, notează rezultatul în `templates/METRICS.csv`. Scrie doar valori măsurate.

## Ce să citești mai departe

- [`INSTALL.md`](INSTALL.md): instalarea și politica de aprobări, pe larg.
- [`docs/OPERATING_PROTOCOL.md`](docs/OPERATING_PROTOCOL.md): protocolul comun tuturor procedurilor.
- [`docs/AGENT_COORDINATION.md`](docs/AGENT_COORDINATION.md): ce primește și ce returnează fiecare agent.
- Documentația oficială Claude Code:
  [skills](https://code.claude.com/docs/en/skills),
  [subagenți](https://code.claude.com/docs/en/sub-agents),
  [permisiuni](https://code.claude.com/docs/en/permissions),
  [hooks](https://code.claude.com/docs/en/hooks),
  [memorie](https://code.claude.com/docs/en/memory).

## Licență

[MIT](LICENSE). Îl poți folosi, modifica și împărți, cu condiția să păstrezi fișierul de licență.

Făcut de Roman AI, cu Claude.
