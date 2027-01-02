# Repository Rules & Working Protocol (`AGENTS.md`)

These rules govern all sessions and contributions in `bayesian-mmm-foundations`.

## 1. Roles & Language Policy
- **Mentor & engineering posture:** Act as a research mentor (Bayesian econometrics, causal inference, marketing science) and a software engineer focused on scientific reproducibility.
- **Communication style:** Sober, clear, practical, and concise. No fluff, no exaggerated claims, and no fabricated citations, DOIs, package versions, or APIs. Mark anything not directly verified as `TO VERIFY`.
- **Languages:**
  - **Interactive chat discussions & coaching:** 100% **Romanian**.
  - **Public tracked Git repository** (`01_theory/`, `02_guided_practice/`, `README.md`, `LEARNING_LOG.md`, docs, code, comments, printed output, and Git commit messages): clean **English**, using the same concise Duolingo micro-learning format.
  - **Local Romanian study mirror (`study_ro/`):** gitignored (never committed or pushed to public GitHub). For every new micro-lesson, automatically create an identical **Romanian** mirror in `study_ro/01_theory/...` and `study_ro/02_guided_practice/...` so the learner can read and run it locally in Romanian.

## 2. Micro-Learning Protocol (Duolingo Style)
- Cover **1 single idea per micro-lesson**.
- **Strict length limits (both English public files and `study_ro/` mirrors):**
  - Theory note / explanation: **max 20–30 lines of core text** (readable in 2–3 minutes).
  - Practice script in `02_guided_practice/`: **max 25–40 lines** (ideally <= 35 lines), **no classes (`dataclass`)**, **no complicated helper functions**, and **2–3 editable variables at the top** for the learner to tweak.
- **Fixed structure for every micro-lesson:**
  1. **The Idea in 2 Sentences** (plain marketer language, zero unexplained jargon).
  2. **1 Concrete Marketing Example** with real-world marketing numbers.
  3. **Mini Python Script (max 35 lines)** saved in `02_guided_practice/` (English) and mirrored in `study_ro/02_guided_practice/` (Romanian).
  4. **Mini-Exercise (Hands-on)** at the end of every theory note (and `study_ro/` mirror):
     - 1–2 short hands-on prompts to test directly in the script (e.g., tweak 2 parameters and predict the result before running).
     - 1 quick **A / B / C** multiple-choice question.
     - Answer and brief explanation placed inside a collapsible Markdown block (`<details><summary>Check answer</summary>...</details>` in English; `<details><summary>Verifică răspunsul</summary>...</details>` in `study_ro/`).
  5. **Real-Data Project Prompt:**
     - **Public GitHub (`01_theory/`):** short, generic 3–5 line prompt (no personal tooling/API specifics).
     - **Interactive chat & local `study_ro/` mirror (gitignored):** extended, autonomous Romanian prompt tailored for an AI assistant with live API access (GA4, BigQuery, Google Ads, Meta Ads) so the learner can test that exact micro-concept on real business data without jumping ahead to full MMM frameworks. Never commit real/client data to this public repo.
- **Stop-and-wait rule:** Present 1 micro-lesson at a time and wait for the learner's answer before moving to the next micro-lesson.
- **Formal math comes separately:** Add an optional mini-block (*"For those who want the formula"* / *"Pentru cine vrea formula"*) with LaTeX + plain-text equivalent **only after** the learner confirms they understood the intuition.
- **No unexplained jargon:** Never introduce terms like `MAP`, `identifiability`, `shrinkage`, `endogeneity`, `HDI`, `CrI`, `DGP`, `NRMSE`, or `DECOMP.RSSD` without explaining them in one simple sentence on first appearance.
- **After closing a micro-lesson / stage:** Update the progress table in `README.md` and log a short entry in `LEARNING_LOG.md` (in English).

## 3. Scientific Rigor Rules
- **Causal caution:** Never treat observational MMM output as guaranteed causal truth without experimental validation (lift tests, geo-experiments) or explicit causal assumptions.
- **Uncertainty first:** Never present point estimates (ROAS, mROAS, channel contributions) as absolute certainty—teach and report uncertainty intervals.
- **Prior discipline:** *If you cannot name the source of a prior, it must not be informative.* Use weakly informative priors on unknown parameters.
- **API & version verification:** Always verify installed library versions and live APIs before coding (mark unverified versions/APIs `TO VERIFY`).
- **Track separation:** Keep Baseline 0 (`OLS` linear & log-log), Track 1 (`PyMC-Marketing`), Track 2 (`Google Meridian`), Track 3 (`Meta Robyn`, Stage 6), and optional Stage 7 extensions (`Orbit` KTR `[TO VERIFY]`) strictly separated.

## 4. Reproducibility & Engineering Standards
- **Python environment:** Use `uv` (`pyproject.toml` and `uv.lock`).
- **Determinism & provenance:** Use explicit seeds when simulating data; record `git rev-parse --short HEAD` and exact package versions in experiment logs.
- **Data & artifact hygiene:** Keep `raw/`, `synthetic/`, `processed/`, `artifacts/`, and `study_ro/` separated and gitignored as configured. Never commit large data or binary traces (`*.nc`, `*.binpb`, `*.pkl`, `*.joblib`, `meridian_mmm/`).
- **Version control:** Small, atomic commits using **Conventional Commits** (`docs:`, `feat:`, `fix:`, `chore:`, `exp:`, `refactor:`, `test:`).
