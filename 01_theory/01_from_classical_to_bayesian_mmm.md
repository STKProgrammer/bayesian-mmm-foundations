# Micro-lecția 1.1 — MMM Clasic vs. MMM Bayesian (Prior + Date noi)

## 1. Ideea în 2 propoziții
**MMM (Marketing Mix Modeling)** estimează din date agregate (bugete săptămânale și vânzări totale) cât vinde fiecare canal media.
Diferența dintre **Clasic** și **Bayesian** este simplă: modelul **Clasic** se uită *doar* la datele noi, pe când modelul **Bayesian** combină inteligent ce știai deja (**Prior**) cu datele noi ca să nu reacționeze exagerat la zgomot.

## 2. Exemplu concret din marketing
Conduci campaniile pe **Google Search**. Dintr-un test făcut anul trecut, știi că Search aduce cam **2.0 lei vânzări la 1 leu cheltuit** (`ROAS = 2.0`). Aceasta este informația ta de plecare (**Prior**).
Luna asta (doar **4 săptămâni**) ai avut noroc și datele arată **ROAS = 3.5**.
- **Modelul Clasic** uită complet testul de anul trecut și îți spune: *„ROAS e 3.5! Dublează bugetul acum!”*
- **Modelul Bayesian** cântărește ambele surse: 4 săptămâni sunt prea puține ca să anuleze un test solid, așa că actualizează prudent estimarea la **~2.43**. Dacă însă rezultatul de `3.5` se menține **50 de săptămâni**, datele noi câștigă și modelul Bayesian urcă la **~3.25**.

## 3. Mini-script Python (joacă-te cu cifrele)
Rulează scriptul [01_classic_vs_bayesian.py](../02_guided_practice/01_classic_vs_bayesian.py):

```bash
python3 02_guided_practice/01_classic_vs_bayesian.py
```

Schimbă pe rând `SAPTAMANI_NOI = 4` în `50`, apoi modifică `ROAS_ANTERIOR` și observă cum se mută balanța între **Prior** și **Date noi**.

## 4. Întrebare rapidă
Ai un test anterior solid (`Prior = 2.0`), iar în ultimele **2 săptămâni** un canal nou arată `ROAS = 4.5`. Ce face un model **Bayesian** față de unul **Clasic**?
- **A)** Exact ca modelul Clasic: sare direct la `4.5`, ignorând testul anterior.
- **B)** Rămâne blocat permanent la `2.0` și nu se mișcă deloc, indiferent câte date noi vin.
- **C)** Se mișcă ușor în sus dinspre `2.0` spre `4.5`, dar rămâne prudent până se adună mai multe săptămâni de dovezi.
