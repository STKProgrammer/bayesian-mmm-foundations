# Stage 1.1 — From Classical MMM to Bayesian MMM

> **Goal:** Understand *why* classical regression breaks on real online marketing budgets, what Bayesian MMM actually adds (and what it *cannot* fix on its own), and how to see all of this directly on a 2D probability map—without heavy math or black-box libraries.

---

## 1. The Marketing Story: Two Channels, One Peak Season, and a CFO Question

Picture a typical e-commerce team planning Q1 after two years of weekly data (`104` weeks).
You run two major paid channels: **Paid Search** and **Paid Social**.

In reality—not in a textbook—your team does not randomize budgets week by week:
- Whenever Q4, Black Friday, or a big promo arrives, you raise **both** Search and Social budgets together.
- In quiet January weeks, you cut **both** budgets together.
- Weekly revenue also jumps up and down due to weather, stockouts, email blasts, and seasonal demand.

Now your CFO asks two practical questions:
1. *"What is the true incremental return per euro spent (**ROAS**) for Search vs. Social?"*
2. *"Are we confident enough to move 30% of our Social budget into Search next quarter?"*

Here is the trap of **classical Marketing Mix Modeling** (starting with **Baseline 0: Ordinary Least Squares / OLS**):
- Classical OLS searches for **one single best-fit pair** of numbers `(Search ROAS, Social ROAS)`.
- When Search and Social move up and down together, thousands of different combinations explain weekly sales almost equally well: *"maybe Search is 3.0 and Social is 0.4... or maybe Search is 1.0 and Social is 2.4."*
- Handing the CFO a single point estimate hides that trade-off—and can even spit out a **negative ROAS** on noisy data.

**Bayesian MMM** reframes the question honestly:
- Instead of betting on one fragile point, it scores **every plausible pair** `(Search ROAS, Social ROAS)` and outputs a **probability map** (a full distribution of answers).
- When the data alone cannot separate Search from Social, the map visibly stretches into a wide diagonal band—warning you *"do not reallocate 30% of budget yet; run an experiment first!"*
- When you *do* have credible external evidence (for example, a randomized **lift test** on Search), Bayes' rule lets you anchor that channel cleanly—and the whole map sharpens around reality.

### Where the Major MMM Paradigms Sit (Big Picture)
Before touching the lab, keep three distinct families clear:
- **Baseline 0 — Classical OLS (Linear and Log-Log):** The simplest econometric starting point. *Linear OLS* assumes every extra euro brings the same constant incremental sales (`ROAS`). *Log-Log OLS* models percentage changes (constant *elasticity*, which naturally curves with diminishing returns), but still gives fragile estimates when budgets are correlated or confounders are missing.
- **Frequentist Regularized / Evolutionary MMM (e.g., Meta Robyn — Track 3, Stage 6):** Uses **Ridge regression** (which shrinks channel slopes toward zero to tame collinearity) wrapped inside an evolutionary search (`Nevergrad`) that outputs a **Pareto front** of candidate models balancing prediction error (`NRMSE`) and spend-vs-effect alignment (`DECOMP.RSSD`). **Robyn is NOT Bayesian:** its cloud of Pareto solutions is a set of competing deterministic models, not a probability distribution updated via Bayes' rule.
- **Bayesian MMM (e.g., `PyMC-Marketing` Track 1, `Google Meridian` Track 2):** Combines data evidence (*likelihood*) with explicit, documented beliefs (*priors*) via Bayes' rule to produce a full **posterior distribution** and honest uncertainty intervals for ROAS and budget decisions.

---

## 2. Interactive Python Mini-Lab (See Uncertainty on a 2D Map)

Instead of trusting equations on faith, run the self-contained playground script (Python standard library only, zero heavy dependencies, zero manual matrix inversion):

```bash
uv run python 02_guided_practice/01_classic_vs_bayesian_playground.py
```

The script simulates `104` weeks of marketing data where **we know the hidden ground truth**:
- True `Search ROAS = 2.00`
- True `Social ROAS = 1.20`

It evaluates every candidate pair `(Search ROAS, Social ROAS)` on a simple 2D grid and prints an **ASCII probability map** (`#` = highest posterior probability, `T` = hidden truth, `O` = single classical OLS point).

### What to Observe Across the 3 Guided Experiments
1. **Experiment 1A vs. 1B — Correlated vs. Independent Budgets:**
   - When Search and Social scale together (`corr ~ 0.94`), the map stretches into a **long diagonal ridge** from top-left to bottom-right. The model knows the *combined* sales impact of both channels, not how to split it (`P(Search > Social) ~ 48%` — a coin flip!).
   - When budgets vary independently (`corr ~ 0.00`), the diagonal collapses into a tight bullseye around `T` (`P(Search > Social) ~ 93%`).
2. **Experiment 2A vs. 2B — Good Lift Test vs. Biased Lift Test (on correlated budgets):**
   - **Good lift test (`2.0 ± 0.25` on Search):** Anchoring Search collapses the diagonal onto `T`—and **automatically sharpens Social too**, even though Social kept a weak prior!
   - **Biased lift test (`3.2 ± 0.25` on Search, e.g., inflated platform attribution):** Because Search and Social share a diagonal trade-off, over-crediting Search **drags Social down toward zero** and produces `P(Search > Social) = 100%`—confidently wrong!
3. **Experiment 3 — Hidden Black Friday / Unobserved Promo (Confounding):**
   - During `12` promo weeks, *both* organic demand (`+220`) and media spend (`+35` per channel) jump together, but the promo flag is omitted from the model.
   - **Both** classical OLS (`O`) and the entire Bayesian cloud (`#`) fly up and to the right, far away from `T` (`Search ~ 3.4`, `Social ~ 3.2`).
   - **Takeaway:** Bayesian inference honestly maps *statistical uncertainty*, but it **cannot rescue a model missing a major confounder like Black Friday**.

### How to Experiment Yourself
Open [`02_guided_practice/01_classic_vs_bayesian_playground.py`](../02_guided_practice/01_classic_vs_bayesian_playground.py), change `MODE = "guided"` to `MODE = "custom"` (line 26), and edit any of the `CUSTOM_*` knobs right below it (`CUSTOM_SPEND_CORRELATION`, `CUSTOM_NOISE_LEVEL`, `CUSTOM_USE_LIFT_TEST`, `CUSTOM_LIFT_TEST_MEAN`, `CUSTOM_HIDDEN_PROMO_WEEKS`, `CUSTOM_RANDOM_SEED`), then re-run the same command.

---

## 3. Plain-Language Glossary (Marketer Translation)

- **DGP (Data Generating Process):** The true, hidden real-world recipe that actually created the sales numbers; in simulations we know it so we can grade our models honestly.
- **OLS (Ordinary Least Squares):** Classical regression that picks the single line minimizing squared prediction errors, without using priors or showing a joint probability map.
- **Log-Log Regression:** A classical OLS variant on logged sales and logged spend where each coefficient is an *elasticity* (% change in sales for a 1% change in spend).
- **Collinearity:** When two channels' budgets rise and fall together (like Search and Social in Q4), making it hard for any model to tell which channel caused the lift.
- **Identifiability:** Whether the data actually contain enough distinct signal to separate two parameters uniquely (along a diagonal ridge, Search and Social are weakly identified).
- **Ridge Regression / Shrinkage:** A frequentist penalty that pulls unstable channel coefficients closer to zero to reduce wild swings, at the cost of downward bias.
- **Prior:** Your documented belief about a channel's ROAS *before* looking at the current weekly sales dataset; if you cannot name a credible source (like a lift test), it must stay wide and weakly informative.
- **Likelihood:** How well a candidate `(Search ROAS, Social ROAS)` pair explains the observed weekly sales data (smaller squared error = higher likelihood).
- **Posterior:** Your updated probability map over every candidate `(Search ROAS, Social ROAS)` pair *after* combining the prior with the data likelihood.
- **MAP (Maximum A Posteriori):** The single highest peak on the posterior map (a point summary—useful, but throwing away the width and shape of the map).
- **Credible Interval (`CrI`) / HDI (Highest Density Interval):** The range of ROAS values holding a stated share (e.g., 95%) of posterior probability; `HDI` is the narrowest such range containing the most probable values.
- **Confounding / Endogeneity:** When an outside driver (like Black Friday demand) boosts both sales and ad budgets at the same time—or when marketers raise spend *because* they expect higher demand—causing the model to wrongly credit ads for organic sales.
- **Pareto Front (`NRMSE` vs. `DECOMP.RSSD` in Robyn):** A curve of competing candidate models where improving prediction error (`NRMSE`, normalized root mean squared error) worsens how closely attributed sales shares match spend shares (`DECOMP.RSSD`, decomposition root sum of squared distance)—a deterministic trade-off set, not a Bayesian posterior.

---

## 4. Compact Mathematical Summary (Symbol by Symbol)

Keep the formulas short and anchored directly to what the 2D grid script just computed.

### A. Baseline 0: Linear OLS vs. Log-Log OLS
1. **Linear MMM (constant marginal ROAS):**
   $$y_t = \beta_0 + \beta_1 x_{1,t} + \beta_2 x_{2,t} + \varepsilon_t$$
   - *Plain text:* `y[t] = beta_0 + beta_1 * x1[t] + beta_2 * x2[t] + eps[t]`
   - **Symbols:**
     - `y[t]`: total sales in week `t`.
     - `beta_0`: baseline organic sales when ad spend is zero.
     - `x1[t]`, `x2[t]`: weekly spend on Search and Social.
     - `beta_1`, `beta_2`: incremental sales per 1 unit of spend (`Search ROAS`, `Social ROAS`).
     - `eps[t]`: unexplained weekly noise, assumed centered at `0` with spread `sigma`.

2. **Log-Log MMM (constant elasticity baseline):**
   $$\log(y_t) = \alpha_0 + \eta_1 \log(x_{1,t}) + \eta_2 \log(x_{2,t}) + \varepsilon_t$$
   - *Plain text:* `log(y[t]) = alpha_0 + eta_1 * log(x1[t]) + eta_2 * log(x2[t]) + eps[t]`
   - **Symbols:** `eta_1`, `eta_2` are channel *elasticities* (a 1% spend increase yields roughly an `eta_m`% sales increase), which automatically creates diminishing returns when `0 < eta_m < 1`, though zero-spend weeks require special care.

### B. Classical Fit vs. Ridge Penalty
- **OLS** picks the single pair `(beta_1, beta_2)` minimizing total squared error:
  $$\text{SSE}(\beta_1, \beta_2) = \sum_{t=1}^{T} \left(y_t - \hat{y}_t\right)^2$$
  - *Plain text:* `SSE(beta_1, beta_2) = sum over weeks t of (y[t] - y_hat[t])^2`
- **Ridge** adds a penalty pushing slopes toward zero:
  $$\text{Loss}_{\text{Ridge}} = \text{SSE}(\beta_1, \beta_2) + \lambda \left(\beta_1^2 + \beta_2^2\right)$$
  - *Plain text:* `Ridge_Loss = SSE(beta_1, beta_2) + lambda * (beta_1^2 + beta_2^2)`
  - **Symbol:** `lambda > 0` controls how hard slopes are pulled toward zero (*shrinkage*). Mathematically, minimizing `Ridge_Loss` gives the **same single peak (`MAP`)** as a Bayesian model with a zero-centered bell-curve prior of width `tau`, where `lambda = sigma^2 / tau^2`—but Ridge does not output the full 2D posterior map or support non-zero lift-test priors directly.

### C. Bayes' Rule on Our 2D Grid
For every cell `(beta_1, beta_2)` on the grid:
$$p(\beta_1, \beta_2 \mid y) \propto p(y \mid \beta_1, \beta_2)\, p(\beta_1)\, p(\beta_2)$$
- *Plain text:* `posterior(b1, b2 | data) proportional_to likelihood(data | b1, b2) * prior(b1) * prior(b2)`
- **How the script computes it (in log space to avoid underflow):**
  - `log_likelihood(b1, b2) = -0.5 * SSE(b1, b2) / sigma^2` *(lower error = higher score)*
  - `log_prior(b) = -0.5 * ((b - prior_mean) / prior_sd)^2` *(closer to prior belief = higher score)*
  - `log_posterior(b1, b2) = log_likelihood + log_prior(b1) + log_prior(b2)`
  - Exponentiate and divide by the sum over all grid cells so the entire 2D map adds up to `100%` probability.

---

## 5. Two Practical Decision & Experiment Questions

Answer these after running and tweaking `02_guided_practice/01_classic_vs_bayesian_playground.py`:

1. **The CFO Pitch:** After comparing **Experiment 1A** (correlated budgets) and **Experiment 2A** (same correlated budgets + a good Search lift test), what concrete budget recommendation would you give the CFO in Scenario 1A versus Scenario 2A—and why is the `P(Search > Social)` metric plus the 95% `CrI` more honest than a single OLS number?
2. **When Calibration Backfires vs. When Black Friday Bites:** Compare **Experiment 2B** (biased Search lift test at `3.2`) and **Experiment 3** (hidden Black Friday promo). In which experiment does one bad assumption hurt the *other* channel downward, and in which experiment do *both* channels get inflated upward? What practical safeguard would you put in place as a Head of Marketing before trusting an MMM report?
