# Instalare — fără suprascrierea configurațiilor existente

## Regula inițială
Nu copia întregul pachet peste un proiect care conține deja `.claude/`. Setările `CLAUDE.md`, hooks, MCP, skills și permisiunile pot intra în conflict. Instalatorul din acest pachet este **DRY-RUN implicit** și refuză suprascrierea oricărui fișier existent.

## Instalare din VS Code / Cursor
1. Deschide terminalul integrat în proiectul țintă (macOS / Linux / Windows cu Python 3).
2. Despachetează arhiva în afara repository-ului, de preferat într-un folder temporar.
3. Rulează `python3 scripts/install.py --target /cale/catre/repository` **din folderul pachetului**. Afișează ce ar fi copiat, fără modificări.
4. Verifică manual conflictele și setările existente. Pentru orice fișier conflictual, fă un merge conștient. Scriptul nu face merge automat.
5. Numai după ce ai inspectat lista: `python3 scripts/install.py --target /cale/catre/repository --apply --confirm I_APPROVE_INSTALL`.
6. Intri în sesiunea Claude Code (cu terminalul ori extensia VS Code), verifici `/status`, `/doctor`, `/permissions`, `/agents`, `/context` și apoi rulezi `/wf-inventory`.
7. Începi cu `/wf-router <sarcină>` sau direct `/wf-01-precision-bug-fix <brief>`.

## Politica de aprobări
- `.claude/settings.json` setează implicit `plan`, blochează auto și bypass și adaugă reguli `ask` pentru scriere și Bash.
- Un PreToolUse hook returnează `ask` pentru toate comenzile shell și toate tool-urile MCP, inclusiv cele read-only. Este intenționat strict; poate necesita aprobări repetate.
- Hook-ul refuză câteva comenzi recunoscute ca distructive, dar nu este garanție exhaustivă de securitate. Permisiunile finale depind de versiune, managed settings, modul de execuție, tool-uri și alte pluginuri/mods.
- Dacă `python3` nu există în PATH, hook-ul nu va funcționa. `onFailure: block` face ca el să blocheze acțiunea la eșec în Claude Code v2.1.295+; versiunile anterioare trebuie evaluate separat. Nu considera instalarea operațională până nu ai verificat versiunea și că hook-urile sunt încărcate.
- Subagenții Architect și QA au doar tool-uri read-only. Builder are tool-uri de scriere, dar este constrâns de Plan mode, approvals și hooks.

## De ce 30 skills manuale
Fiecare task este invocat separat. Nu încărcăm automat 30 de proceduri în context. Skills sunt proceduri, `CLAUDE.md` este politica permanentă.

## Important despre /fork, /grill-me și Agent Teams
- Nu executa automat `/fork` pentru fiecare sarcină: duplică contextul dacă se folosește forking-ul conversației.
- Nu presupune că `/mattpocock-skills:grill-me` este prezent; auditul trebuie să o confirme.
- Agent Teams este experimental și dezactivat implicit. Pachetul NU îl activează.
- Managerul este conversația principală; 4 roluri nu presupun 4 sesiuni autonome plătite în paralel.

## Calibrare
Nu există baseline real de cost sau calitate în acest pachet. Completează `templates/METRICS.csv` pe proiecte reale, fără valori inventate. Scorul compozit este o propunere, nu un rezultat demonstrat.
