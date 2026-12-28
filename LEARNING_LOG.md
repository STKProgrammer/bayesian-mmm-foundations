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

### 2026-12-28 — [Stage 0] Repository Scaffolding & Governance Setup
- **Commit & Environment:** baseline `e212232` (`[update after Step 0 commit]`) | Python `3.12.16` | `uv 0.13.9` | Heavy modeling libraries: none installed yet (R deferred to Stage 6).
- **Concept:** Research repository architecture, reproducibility conventions, and separation of the three MMM tracks (`PyMC-Marketing`, `Google Meridian`, `Meta Robyn`).
- **What I Understood (in my own words):**
  - `[To be completed by author after reviewing Step 0 files.]`
- **Marketing Intuition vs. Statistical Rigor:**
  - *Marketing perspective:* Stakeholders want actionable channel ROAS and budget recommendations quickly.
  - *Statistical reality / constraint:* Without a clean experimental protocol, locked environments, synthetic ground-truth validation, and explicit causal assumptions, MMM outputs risk becoming unrepeatable curve-fitting.
- **Errors, Pitfalls & Surprises:**
  - Audited workspace before writing files: confirmed `Apache-2.0` license already existed and repository slug is `bayesian-mmm-foundations`; confirmed `uv` is available and R is not yet installed.
- **Open Questions (Future Paper / Advisor Discussion):**
  - Which exact research question in `research/RESEARCH_QUESTIONS.md` will become the primary focus once synthetic recovery experiments (Stage 2–3) are completed?
