# Working Conventions & Reproducibility Standards

## 1. File & Notebook Naming
- Use numbered lowercase `snake_case`: `NN_short_descriptive_name.{md,py,ipynb}` (e.g., `01_geometric_adstock.md`, `02_hill_saturation_recovery.py`).
- Reusable Python code (synthetic DGPs, evaluation metrics, plotting utilities) belongs in `src/` as importable modules—never copy-pasted across notebooks.
- Keep notebooks thin: load modules from `src/`, run experiments, inspect diagnostics, and summarize findings.

## 2. Git Workflow & Commit Messages
- Default branch: `main` (standard `SHA-1` repository format).
- Prefer small, atomic commits corresponding to one micro-concept or one focused engineering task.
- Use **Conventional Commits**:
  - `docs:` documentation, roadmap, theory notes, bibliography updates
  - `feat:` new reusable code in `src/` or new experiment scripts
  - `exp:` new synthetic or applied experiment results/notes
  - `fix:` bug fixes or statistical/diagnostic corrections
  - `refactor:` code restructuring without behavior change
  - `chore:` environment, lockfile, tooling, `.gitignore`, metadata
  - `test:` unit tests or parameter-recovery verification tests
- Example: `docs(setup): initialize repository skeleton and governance files`

## 3. Standard Experiment Structure
Every executable experiment (in `02_guided_practice/`, `03_applied_projects/`, or `05_exercises_and_diagnostics/`) must follow this exact sequence:

1. **HYPOTHESIS** — Clear, falsifiable question or expectation (e.g., parameter recovery under collinearity `rho = 0.85`).
2. **DGP / DATA** — Exact data generating process (equations, true parameter values, sample size, random seed) or dataset provenance.
3. **MODEL** — Likelihood, priors (with explicit justification per the prior rule), transformations, and sampler settings.
4. **DIAGNOSTICS** — Convergence (`R-hat`, Bulk/Tail ESS, divergences), prior predictive checks, posterior predictive checks, and recovery metrics against ground truth.
5. **CONCLUSION** — Substantive findings reported with uncertainty intervals (never bare point estimates).
6. **LIMITATIONS** — Unverified assumptions, identifiability gaps, sensitivity to priors, and causal caveats.

## 4. Reproducibility Rules
- **Environment locking:** Manage Python dependencies with `uv` (`pyproject.toml` + `uv.lock`). Keep Track 1 (`PyMC-Marketing`), Track 2 (`Google Meridian`), and Track 3 (R / `Meta Robyn`) separated so dependencies do not conflict.
- **Provenance header:** Every experiment record and `LEARNING_LOG.md` entry must log:
  - Short commit hash: `git rev-parse --short HEAD`
  - Python version and exact versions of core libraries used
  - Random seed(s) for synthetic data generation and MCMC sampling
- **Data integrity (optional but recommended):** When saving generated synthetic CSV files locally in `04_data/synthetic/`, record their `SHA-256` checksum (e.g., `sha256sum <file>.csv`) in the experiment note so regeneration can be verified bit-for-bit.

## 5. Version Drift & Artifact Hygiene
- **Verify APIs before coding ("version drift"):** Open-source MMM ecosystems evolve quickly. Always inspect the installed version (`python -c "import <pkg>; print(<pkg>.__version__)"`) and verify function signatures before relying on older tutorials:
  - Example: `pymc-marketing` APIs can differ across `0.19.x` and later versions `[TO VERIFY at Stage 4]`.
  - Example: `Meta Robyn` uses `robyn_write()` rather than the deprecated `robyn_save()` `[TO VERIFY at Stage 6]`.
- **Framework-specific artifact caveats:**
  - `Google Meridian` model saving/output directory paths require a trailing slash (e.g., `'meridian_mmm/'`) `[TO VERIFY at Stage 5]`.
- **Git exclusions:** Never commit large datasets, raw exports, MCMC posterior traces (`*.nc`), serialized Meridian models (`*.binpb`), pickled models (`*.pkl`, `*.joblib`), or generated folders (`artifacts/*`, `meridian_mmm/`). Only `.gitkeep` placeholders and lightweight reproducible code/notes belong in Git.
