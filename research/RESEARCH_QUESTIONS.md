# Candidate Research Questions

Working list of potential thesis, applied research paper, or PhD proposal directions. Questions will be refined as synthetic experiments (Stages 2–3) and multi-framework benchmarks (Stages 4–6) produce empirical evidence.

---

## RQ1 — Joint Identifiability of Adstock and Saturation Under Spend Collinearity
- **Core question:** Under realistic online marketing spend collinearity and limited weekly observations (e.g., 104–156 weeks), how severely do adstock decay and Hill saturation parameters trade off in posterior recovery, and what experimental or hierarchical information is minimally required to restore identifiability?
- **Planned evaluation:** Synthetic DGP grid varying spend correlation, sample length, and signal-to-noise ratio.
- **Status:** `[ ]` Candidate

## RQ2 — Prior Sensitivity and Weakly Informative vs. Domain-Informed Priors
- **Core question:** How sensitive are estimated channel ROAS, mROAS, and budget allocations to prior specification on adstock, saturation, and channel coefficients when data are weakly informative, and how should prior predictive checks bound implausible marketing responses?
- **Planned evaluation:** Systematic prior sensitivity sweep with posterior interval coverage and decision-regret metrics.
- **Status:** `[ ]` Candidate

## RQ3 — Experimental Calibration of Observational Bayesian MMM (Lift Tests & Geo-Experiments)
- **Core question:** How much reduction in estimation bias and posterior uncertainty is achieved by calibrating an observational Bayesian MMM with one or more randomized lift tests / geo-experiments—especially in the presence of unmeasured demand confounding?
- **Planned evaluation:** Confounded synthetic DGP comparing uncalibrated MMM vs lift-calibrated MMM (`PyMC-Marketing` / `Google Meridian`).
- **Status:** `[ ]` Candidate

## RQ4 — Methodological Comparison: Bayesian MMM vs. Frequentist Ridge + Evolutionary Baseline
- **Core question:** On identical synthetic datasets with known ground truth, how do Bayesian MMM frameworks (`PyMC-Marketing`, `Google Meridian`) compare against a frequentist ridge + evolutionary baseline (`Meta Robyn`) in terms of true-parameter recovery, out-of-sample prediction, and stability of budget recommendations?
- **Planned evaluation:** Controlled benchmark across clean and confounded DGPs (Stage 6 synthesis).
- **Status:** `[ ]` Candidate

## RQ5 — Geo-Level Aggregation and Imputation Bias in Hierarchical MMM
- **Core question:** When national-level spend or missing regional covariates are imputed/disaggregated down to geo level in hierarchical MMM, what bias is introduced into media elasticities and per-capita response curves?
- **Planned evaluation:** Multi-geo synthetic DGP contrasting true geo-level spend against population-weighted / imputed national spend (Stage 5).
- **Status:** `[ ]` Candidate

## RQ6 — Propagating Posterior Uncertainty into Marketing Budget Optimization
- **Core question:** How much expected revenue is lost (or risk reduced) when budget optimization ignores posterior parameter uncertainty (plug-in point estimates) compared to risk-aware / posterior-expected optimization across full MCMC draws?
- **Planned evaluation:** Decision-theoretic comparison of plug-in optimal allocation vs full-posterior expected-utility / CVaR allocation.
- **Status:** `[ ]` Candidate
