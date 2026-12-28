# Bayesian Marketing Mix Modeling: From Foundations to Applied Research

A structured learning repository, reproducible experimentation lab, and research foundation covering Bayesian Marketing Mix Modeling (MMM), causal inference, and marketing econometrics.

## Purpose
This repository bridges applied online marketing experience with rigorous Bayesian statistics and econometric methodology. It progresses incrementally—one micro-concept at a time—from synthetic Data Generating Processes (DGPs) and MCMC diagnostics to applied open-source MMM frameworks and research-grade questions.

## Technical Tracks
The three modeling tracks are intentionally kept **separate** to preserve clean environments and fair methodological comparisons:

- **Track 1 (Primary) — Python / `PyMC-Marketing`**
  Bayesian MMM in Python with optional `numpyro`/JAX sampling for fast CPU execution, experimental lift-test calibration, uncertainty-aware ROAS/mROAS estimation, and budget optimization.
- **Track 2 (Geo / Enterprise) — Python / `Google Meridian`**
  Geo-level hierarchical Bayesian MMM supporting per-capita scaling, reach & frequency, geo-experiment calibration, `ModelReviewer`, and Scenario Planner (GPU runtime such as Google Colab recommended for larger fits).
- **Track 3 (Comparative Baseline — Scheduled for Stage 6) — R / `Meta Robyn`**
  Frequentist comparative baseline combining ridge regression with multi-objective evolutionary optimization (non-Bayesian; relies on Python `Nevergrad`). Deferred until Stage 6 to keep the initial Python environment minimal.

## Environment Baseline
- **Python:** `3.12.16` (`.python-version` pinned to `3.12`, `requires-python = ">=3.11,<3.14"`).
- **Environment Manager:** `uv` (`pyproject.toml` + `uv.lock` initialized with zero heavy modeling dependencies yet; scientific/modeling packages added incrementally per stage).
- **R Runtime:** Not installed yet (deferred to Stage 6).

## Repository Structure
```text
.
├── AGENTS.md                        # Permanent mentoring, rigor, and reproducibility rules
├── LEARNING_LOG.md                  # Chronological study log and research reflections
├── LICENSE                          # Apache License 2.0
├── README.md                        # Project overview and progress tracker
├── pyproject.toml                   # Minimal uv project configuration
├── uv.lock                          # Locked dependency graph (uv)
├── .python-version                  # Pinned Python version (3.12)
├── .gitignore                       # Exclusions for Python, Jupyter, R, data, and traces
├── docs/
│   ├── CONVENTIONS.md               # Naming, Git, experiment format, and reproducibility rules
│   └── ROADMAP.md                   # Stage-by-stage curriculum (Stage 0 -> Stage 7)
├── research/
│   ├── BIBLIOGRAPHY.md              # Structured literature index (verified primary sources + [TO ADD])
│   ├── LITERATURE_MATRIX.md         # Paper-by-paper synthesis matrix
│   └── RESEARCH_QUESTIONS.md        # Candidate thesis / paper directions
├── 00_setup/                        # Environment notes and repository metadata
├── 01_theory/                       # Concept notes (intuition, math, assumptions)
├── 02_guided_practice/              # Focused synthetic-data mini-experiments
├── 03_applied_projects/             # End-to-end track implementations
├── 04_data/                         # Separated raw/, synthetic/, and processed/ data
├── 05_exercises_and_diagnostics/    # MCMC checks, recovery tests, and stress tests
├── src/                             # Reusable Python modules (e.g., synthetic DGP)
└── artifacts/                       # Local outputs and traces (gitignored except .gitkeep)
```

## Progress Tracker
Legend: `[ ]` Not started · `[~]` In progress · `[x]` Completed

| Stage | Scope | Status | Notes |
| :---: | :--- | :---: | :--- |
| **0** | Setup, environment audit, conventions, license & bibliography | `[x]` | Scaffolding (`75960f8`), `uv` init (`pyproject.toml`/`uv.lock`), alignment audit & initial bibliography populated |
| **1** | Foundations: classical vs Bayesian MMM, Bayes' theorem, causal DAGs | `[ ]` | — |
| **2** | MMM mechanics & synthetic DGP (adstock, saturation, identifiability, controls) | `[ ]` | — |
| **3** | MCMC & diagnostics (`R-hat`, ESS, divergences, prior/posterior predictive checks) | `[ ]` | — |
| **4** | Track 1 — `PyMC-Marketing` (baseline, ROAS/mROAS, calibration, optimization) | `[ ]` | — |
| **5** | Track 2 — `Google Meridian` (geo-hierarchical MMM, reach & frequency, geo-lift) | `[ ]` | — |
| **6** | Track 3 — `Meta Robyn` (frequentist baseline & methodological comparison) | `[ ]` | Deferred to Stage 6 |
| **7** | Advanced research directions & manuscript preparation (`CITATION.cff`) | `[ ]` | — |

## License
This repository is licensed under the **Apache License 2.0**. See [LICENSE](LICENSE) for full terms.
