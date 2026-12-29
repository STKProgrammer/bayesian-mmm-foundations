# Research & Learning Roadmap

Progressive plan from initial repository setup (Stage 0) to applied research synthesis (Stage 7). Each stage is broken down into single micro-concepts executed one at a time per `AGENTS.md`.

---

## Stage 0 — Setup, Environment Audit, Conventions, License & Bibliography
- Audit local environment (Git, Python `3.12.16`, `uv`, R availability).
- Establish governance (`AGENTS.md`), documentation (`README.md`, `docs/CONVENTIONS.md`), progress tracking, and `Apache-2.0` license.
- Initialize `research/` templates (`RESEARCH_QUESTIONS.md`, `LITERATURE_MATRIX.md`, `BIBLIOGRAPHY.md`).
- Initialize minimal `uv` project configuration when moving to executable experiments (no heavy modeling dependencies installed prematurely).

## Stage 1 — Foundations: From Classical to Bayesian MMM & Causal Inference
- **Baseline 0 — Classical OLS (linear and log-log):** simple econometric starting point for marketing response (linear marginal ROAS vs. log-log constant elasticity) and its limitations under collinearity, noise, and unobserved confounders.
- Bayes' theorem in marketing response: priors, likelihood, posterior, and posterior predictive distributions.
- Prior discipline: weakly informative priors vs. domain-informed priors and prior predictive checks.
- Causal inference foundations for MMM: Directed Acyclic Graphs (DAGs), confounding (seasonality, demand shocks, promotions), selection bias, and endogeneity of media spend (e.g., budget targeting and reverse causality).

## Stage 2 — MMM Mechanics & Synthetic Simulator (DGP with Known Ground Truth)
- Designing a clean, deterministic synthetic Data Generating Process (`src/`) with known true parameters; benchmarking **Baseline 0 (OLS linear & log-log)** against nonlinear dynamics.
- **Adstock (carryover):** geometric decay, delayed/Weibull adstock `[TO VERIFY parameterization per framework]`, and lag truncation.
- **Saturation (shape / diminishing returns):** Hill function, logistic/Michaelis–Menten forms, and spend scaling.
- **Identifiability:** coupling between adstock decay, saturation half-saturation point, and channel slope under correlated spend series.
- **Controls & time structure:** baseline trend, seasonality (Fourier terms / indicators), holidays, price/promotions, and macroeconomic controls.

## Stage 3 — MCMC & Bayesian Diagnostics
- Intuition of Hamiltonian Monte Carlo (HMC) and No-U-Turn Sampler (NUTS).
- Convergence and efficiency diagnostics: `R-hat`, Bulk/Tail Effective Sample Size (ESS), rank plots, energy/BFMI.
- Divergent transitions: causes (funnel geometry, non-identifiability, poor reparameterization) and systematic remediation.
- Prior predictive checks, posterior predictive checks (PPC), and parameter recovery studies against known synthetic ground truth.

## Stage 4 — Track 1: `PyMC-Marketing` (Primary Python Track)
- Verify installed `pymc-marketing` version and live API (`0.19.x` vs newer releases `[TO VERIFY]`).
- Build and diagnose a baseline Bayesian MMM on synthetic data; evaluate optional `numpyro`/JAX backend for fast CPU sampling `[TO VERIFY]`.
- Compute ROAS, marginal ROAS (mROAS), and channel contribution decompositions with full credible intervals (HDI).
- Calibrate observational MMM posteriors with experimental lift tests.
- Perform uncertainty-aware budget optimization and inspect sensitivity to prior and response-curve assumptions.

## Stage 5 — Track 2: `Google Meridian` (Geo / Enterprise Track)
- Verify Python (`3.11–3.13`) and `google-meridian` version/API compatibility `[TO VERIFY]`; configure GPU workflow (e.g., Google Colab) where needed.
- Geo-level hierarchical Bayesian MMM and per-capita scaling.
- Diagnostics with `ModelReviewer` `[TO VERIFY API]`.
- Modeling reach & frequency channels alongside spend/impression channels.
- Incorporating geo-experiments for causal calibration and running budget scenarios with Scenario Planner `[TO VERIFY API]`.

## Stage 6 — Track 3: `Meta Robyn` (Comparative Frequentist Baseline)
- Set up isolated R runtime and Python `Nevergrad` dependency `[TO VERIFY exact R/Robyn version compatibility]`.
- Implement the frequentist baseline (ridge regression + multi-objective evolutionary optimization — explicitly non-Bayesian).
- Model serialization using `robyn_write()` rather than deprecated `robyn_save()` `[TO VERIFY on installed version]`.
- Structured methodological comparison on identical synthetic ground truth: Bayesian posterior uncertainty (`PyMC-Marketing` / `Meridian`) vs Pareto-front frequentist solutions (`Meta Robyn`).

## Stage 7 — Advanced Directions & Research Paper Preparation
- Time-varying media effects (e.g., Gaussian Processes / state-space media coefficients, plus optional extension with **Orbit** Kernel-based Time-Varying Regression `KTR` — maintenance status and Python 3.12 compatibility `[TO VERIFY]`).
- Demand–marketing interactions and endogenous spend allocation.
- Integrated attribution bridging MMM and Multi-Touch Attribution (MTA) / incrementality experiments.
- Structural estimation from geo-experiments.
- Deep causal MMM architectures and identifiability benchmarks.
- Manuscript synthesis, replication package audit, and adding `CITATION.cff` once a publishable draft is ready.
