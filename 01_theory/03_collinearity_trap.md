# Micro-Lesson 1.3 — The Collinearity Trap (When Channels Move Together)

## 1. The Idea in 2 Sentences
**Collinearity** happens when two channels' budgets rise and fall together (for example, raising both Search and Social every campaign peak).
When spend moves in lockstep, the data lose **identifiability**—the model can still measure their *combined* sales lift, but it cannot tell *which* channel deserves the credit.

## 2. Concrete Marketing Example
Suppose Search truly returns **2.0** (`ROAS = 2.0`) and Social truly returns **1.2** (`ROAS = 1.2`) over 2 years (`104` weeks):
- **Budgets move together (`CORRELATION = 0.95`):** The true split `(2.0, 1.2)` gives an average weekly fit error (`RMSE`) of **32.45**, while a completely **flipped** wrong split `(0.8, 2.4)` gives **32.73**—almost identical!
- **Budgets move independently (`CORRELATION = 0.00`):** The true split stays at **32.45**, while the flipped split jumps to **41.17**. Now the model immediately spots that Search beats Social.

## 3. Formulas Explained (Step by Step)
1. **Weekly sales equation (2 channels):**
   $$y_t = \beta_0 + \beta_1 x_{1,t} + \beta_2 x_{2,t} + \varepsilon_t$$
   - *Plain text:* `sales[t] = base + roas_search * search[t] + roas_social * social[t] + noise[t]`
   - **Symbols:** `y_t` = sales in week `t`; `beta_0` = organic baseline (`500`); `x_1,t`, `x_2,t` = Search & Social spend; `beta_1`, `beta_2` = true ROAS (`2.0`, `1.2`); `eps_t` = random weekly noise.
2. **Why collinearity hides the split:** When budgets move almost identically ($x_{2,t} \approx x_{1,t}$), the two terms collapse into one sum:
   $$\beta_1 x_{1,t} + \beta_2 x_{2,t} \approx (\beta_1 + \beta_2)\, x_{1,t}$$
   - *Plain text:* `roas_search * search + roas_social * social ≈ (roas_search + roas_social) * search`
   - The data only see the **sum** (`2.0 + 1.2 = 3.2`), so `(3.0, 0.2)` and `(0.8, 2.4)` give almost the exact same weekly prediction error (`RMSE`, root mean squared error):
   $$\text{RMSE} = \sqrt{\frac{1}{T}\sum_{t=1}^{T}(y_t - \hat{y}_t)^2}$$
   - *Plain text:* `RMSE = sqrt(average of (actual_sales - predicted_sales)^2)` over `T` weeks.
3. **How fast uncertainty blows up (`VIF` — Variance Inflation Factor):**
   $$\text{VIF} = \frac{1}{1 - r^2}, \qquad \text{Uncertainty Multiplier} = \sqrt{\text{VIF}} = \frac{1}{\sqrt{1 - r^2}}$$
   - *Plain text:* `VIF = 1 / (1 - r^2)` and `interval_width_multiplier = 1 / sqrt(1 - r^2)`, where `r` is the spend correlation between the two channels:
     - `r = 0.00` → `VIF = 1.0` → interval width `×1.0` (cleanest)
     - `r = 0.50` → `VIF = 1.33` → interval width `×1.15` (safe)
     - `r = 0.85` → `VIF = 3.60` → interval width `×1.90` (nearly **2× wider**)
     - `r = 0.95` → `VIF = 10.26` → interval width `×3.20` (**over 3× wider** — danger zone!)

## 4. Mini Python Script & Exercise (Hands-on)
Run [03_collinearity_trap.py](../02_guided_practice/03_collinearity_trap.py) (33 lines, standard library only):

```bash
python3 02_guided_practice/03_collinearity_trap.py
```

1. **Break the lockstep:** Change `CORRELATION = 0.95` to `0.00`, and predict whether the gap between `TRUE split` and `FLIPPED` will shrink or explode. Run to check.
2. **Verify the VIF curve:** Test `CORRELATION = 0.50` and `0.85` and compare the RMSE gap with the `VIF` table above.
3. **Quick Check (A / B / C):** Your Search and Meta budgets have a weekly correlation of `0.93` over the past two years. What is the **best** way to help an MMM separate their true ROAS?
   - **A)** Switch to a more complex machine learning algorithm on the exact same correlated data.
   - **B)** Create independent spend variation (staggered budget flights/tests) or calibrate one channel with a randomized lift test (an informative prior from a real experiment).
   - **C)** Ignore the correlation because the model's total sales fit error (`RMSE`) is already very low.

<details>
<summary>Check answer</summary>

**Correct answer: B.** Low total fit error (`RMSE`) does **not** guarantee right channel attribution under collinearity—completely wrong splits produce nearly identical `RMSE` because only the sum `beta_1 + beta_2` is well identified. You need new information: independent spend variation or experimental calibration (a lift test / geo-experiment).

</details>

## 5. Prompt for Your Real Data
> *Copy and apply on your own private marketing dataset (never commit real/client data to this repo):*
> "Load my weekly channel spend CSV for the past 12–24 months. Compute the correlation matrix and `VIF` between all paid channels' weekly spend, flag any pair with correlation above `0.70`, explain which seasonal or campaign habits caused them to move together, and suggest one practical budget-staggering or lift test to break the highest-risk pair."
