# Learning Log

A chronological record of concepts studied, synthetic experiments executed, statistical lessons learned, and open research questions.

---

## Entry Template

```markdown
### YYYY-MM-DD — [Stage X] Concept Title
- **Commit & Environment:** `<short-sha>` | Python `3.12.x` | `uv` | Libraries: `<pkg==ver>`
- **Concept:** Brief name of the micro-concept covered.
- **What I Understood (in my own words):**
  - ...
- **Marketing Intuition vs. Statistical Rigor:**
  - *Marketing perspective:* ...
  - *Statistical reality / constraint:* ...
- **Errors, Pitfalls & Surprises:**
  - ...
- **Open Questions (Future Paper / Advisor Discussion):**
  - ...
```

---

## Sessions

### 2026-12-28 — [Stage 0 / 0.5] Repository Scaffolding, Alignment Audit & Initial Bibliography
- **Commit & Environment:** Step 0 scaffolding `75960f8` (plus Stage 0.5 bibliography & minimal `uv` update pending commit) | Python `3.12.16` | `uv 0.13.9` (`pyproject.toml`, `.python-version`, `uv.lock`) | Heavy modeling libraries: none installed yet (R deferred to Stage 6).
- **Concept:** Research repository governance, reproducibility conventions, three-track separation (`PyMC-Marketing`, `Google Meridian`, `Meta Robyn`), repository alignment audit, and initial bibliography curation with explicit `[TO VERIFY]` tracking.
- **What I Understood (in my own words):**
  - `[To be completed by author after reviewing Stage 0 / 0.5 files.]`
- **Marketing Intuition vs. Statistical Rigor:**
  - *Marketing perspective:* Stakeholders want actionable channel ROAS and budget recommendations quickly.
  - *Statistical reality / constraint:* Without a clean experimental protocol, locked environments, synthetic ground-truth validation, and strict bibliographic provenance (distinguishing peer-reviewed/research literature from secondary practical guides), MMM outputs risk becoming unrepeatable curve-fitting.
- **Errors, Pitfalls & Surprises:**
  - Alignment audit confirmed consistent slug `bayesian-mmm-foundations` across all files, complete `.gitignore` exclusions (`*.nc`, `*.binpb`, `*.pkl`, `*.joblib`, `meridian_mmm/`, `artifacts/*` with `!artifacts/.gitkeep`), and standard verbatim `Apache-2.0` `LICENSE`.
  - Maintained `[TO VERIFY]` labels explicitly on references missing complete author lists, years, or DOIs rather than guessing metadata.
- **Open Questions (Future Paper / Advisor Discussion):**
  - Which exact research question in `research/RESEARCH_QUESTIONS.md` will become the primary focus once synthetic recovery experiments (Stages 2–3) are completed?

### 2026-12-29 — [Stage 1.1] Classical MMM vs. Bayesian MMM (Prior + New Data)
- **Commit & Environment:** previous `cb9cb09` -> Stage 1.1 closure commit | Python `3.12.16` | `uv 0.13.9` | Standard library only (no heavy modeling libraries installed).
- **Concept:** Core difference between Classical MMM (reacts 100% to new noisy data) and Bayesian MMM (blends documented prior evidence with new data weighted by sample strength).
- **What I Understood (in my own words):**
  - Adopted Duolingo-style micro-learning: clean English on public GitHub (`01_theory/`, `02_guided_practice/`) paired with a gitignored local Romanian mirror (`study_ro/`) and hands-on mini-exercises with collapsible answers.
  - Verified intuition via quick check (answer **C**): 2 noisy weeks at `ROAS = 4.5` nudge a Bayesian estimate cautiously upward from a `2.0` prior rather than jumping blindly to `4.5` or freezing at `2.0`.
- **Marketing Intuition vs. Statistical Rigor:**
  - *Marketing perspective:* Short hot streaks (2–4 weeks) often tempt teams to double budgets prematurely.
  - *Statistical reality / constraint:* Precision-weighted Bayesian updating protects against small-sample noise while still letting strong, persistent data (e.g., 50 weeks) dominate the prior.
- **Errors, Pitfalls & Surprises:**
  - Archived the initial 300-line playground script into `02_guided_practice/archive/` after noticing overly complex code slows down conceptual intuition; replaced it with a 28-line focused script.
- **Open Questions (Future Paper / Advisor Discussion):**
  - How should `PRIOR_WEIGHT` be calibrated rigorously from real past lift tests or geo-experiments instead of arbitrary heuristics?

### 2027-01-02 — [Stage 1.2] Credible Intervals & Decision Risk
- **Commit & Environment:** `de9bdf7` -> Stage 1.2 closure commit | Python `3.12.16` | `uv 0.13.9` | Standard library only (no heavy modeling libraries installed).
- **Concept:** Reporting 95% credible intervals (`CrI`) and downside probability (`P(ROAS < break-even)`) instead of relying on bare point estimates.
- **What I Understood (in my own words):**
  - Two channels with the exact same mean ROAS (`2.50`) can have completely different decision profiles: a low-spread channel (`[2.11, 2.89]`) is safe for scaling, while a high-spread channel (`[0.30, 4.62]`) carries substantial loss risk (`18.8%` at break-even `1.50`; `39.7%` at `2.20`) and belongs on a capped test budget.
  - Answered quick check correctly (**B**): allocate large, predictable budget to the narrower interval safely above break-even, and use small controlled tests on wider-interval channels.
- **Marketing Intuition vs. Statistical Rigor:**
  - *Marketing perspective:* Higher mean ROAS looks tempting on a dashboard, but scaling a volatile or small-spend channel creates downside risk and hits diminishing returns.
  - *Statistical reality / constraint:* Standard deviation measures spread in ROAS units (variance squared); weekly autocorrelation means naive i.i.d. resampling underestimates interval width (block resampling is safer), and no uncertainty interval turns observational last-click attribution into causal incrementality.
- **Errors, Pitfalls & Surprises:**
  - Tested tighter margin thresholds (`break-even = 2.20`) and reduced channel uncertainty (`0.30`) directly in `02_uncertainty_intervals.py`, seeing how sensitive downside risk is to true contribution margin.
- **Open Questions (Future Paper / Advisor Discussion):**
  - How do we propagate full posterior uncertainty (not just marginal channel intervals) into multi-channel budget optimization (linking to RQ6)?
