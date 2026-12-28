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
