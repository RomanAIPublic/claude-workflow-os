---
name: wf-18-creative-red-team
description: "Workflow 18 — Creative Red Team; creative — use when user explicitly invokes this specialized pipeline."
argument-hint: "[task brief, scope, files or references]"
disable-model-invocation: true
---

# 18. Creative Red Team

## Misiune
Supune un concept criticii exigente înainte de consumul bugetului de producție.

## Argumentul taskului
`$ARGUMENTS`

Dacă argumentul este gol, folosește solicitarea curentă a utilizatorului. Nu presupune asset-uri, fișiere, skills sau teste neidentificate.

## Inputul care trebuie verificat
Concept, mesaj, storyboard, brand, audiență, referințe, constrângeri.

## Nivel inițial propus
L2; recalibrează la L0–L3 folosind impactul real, incertitudinea și riscul. Pentru L3 folosește 4 roluri, dar managerul este conversația principală, nu încă o instanță separată.

## Execuție — pași obligați, progresivi
1. Descrie în 100 de cuvinte ce vede și înțelege publicul.
2. Criticul construiește 5 obiecții: vag, generic, necredibil, neclar, greu de realizat.
3. Separă defectele obiective de preferințele estetice și ipotezele despre public.
4. Propune remediere minimă pentru fiecare obiecție verificată.
5. Reevaluează o singură dată după revizie, apoi escaladează decizia dacă persistă divergența.

## Aprobări și operațiuni cu efect
- Discover și planificare READ-ONLY la început. Înainte de orice modificare, arată lista fișierelor/efectelor, beneficiul, riscurile, testele și fallback; așteaptă aprobarea explicită a utilizatorului.
- Înainte de acțiuni externe, publicare, trimitere, deploy sau costuri, cere aprobare distinctă. Nu substitui o recomandare de agent pentru aprobarea umană.
- Nu interpreta invocarea acestui skill drept aprobare de modificare.

## Criticul trebuie să atace explicit
- Dezbatere circulară.
- Critică pur subiectivă.
- Eliminarea ideii originale prin compromis.


## Gate de acceptanță
Fiecare critică are efect concret și remediere; alternativele păstrează promisiunea de bază.

Verifică din trei perspective **diferite**: funcționare/probă, adversarial/riscuri, raportare la cerința clientului. Pentru niveluri mici, o singură revizie compactă poate acoperi perspectivele fără agenți suplimentari.

## Deliverables
RED_TEAM_REVIEW.md + prioritized revision plan.

## Format raport final
`SCOPE / EVIDENCE / DECISIONS / APPROVAL / ACTIONS / TESTS(PASS|FAIL|NOT RUN) / QA / RISK / VERDICT`.
Nu produce jurnale imense și nu atribui scoruri fără date observate. Pentru procedura comună, citește DOAR secțiunile necesare din `docs/OPERATING_PROTOCOL.md`.
