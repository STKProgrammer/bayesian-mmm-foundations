# Micro-Lesson 1.3 — The Collinearity Trap (When Channels Move Together)

## 1. The Idea in 2 Sentences
**Collinearity** happens when two channels' budgets rise and fall together (for example, raising both Search and Social every campaign peak).
When spend moves in lockstep, the data lose **identifiability**—the model can still measure their *combined* sales lift, but it cannot tell *which* channel deserves the credit.

## 2. Concrete Marketing Example
Suppose Search truly returns **2.0** (`ROAS = 2.0`) and Social truly returns **1.2** (`ROAS = 1.2`) over 2 years (`104` weeks):
- **Budgets move together (`CORRELATION = 0.95`):** The true split `(2.0, 1.2)` gives an average weekly fit error of **32.45**, while a completely **flipped** wrong split `(0.8, 2.4)` gives **32.73**—almost identical! No model can reliably separate them from observational data alone.
- **Budgets move independently (`CORRELATION = 0.00`):** The true split stays at **32.45**, while the flipped split jumps to **41.17**. Now the model immediately spots that Search beats Social.

## 3. Mini Python Script
Run [03_collinearity_trap.py](../02_guided_practice/03_collinearity_trap.py) (33 lines, standard library only):

```bash
python3 02_guided_practice/03_collinearity_trap.py
```

## 4. Mini-Exercise (Hands-on)
1. **Break the lockstep:** Open `02_guided_practice/03_collinearity_trap.py`, change `CORRELATION = 0.95` to `0.00`, and predict whether the gap between `TRUE split` and `FLIPPED` will shrink or explode. Run to check.
2. **Find the danger zone:** Test `CORRELATION = 0.50` and `0.85`. Notice how fast the model loses the ability to separate the two channels once correlation crosses ~0.85.
3. **Quick Check (A / B / C):** Your Search and Meta budgets have a weekly correlation of `0.93` over the past two years. What is the **best** way to help an MMM separate their true ROAS?
   - **A)** Switch to a more complex machine learning algorithm on the exact same correlated data.
   - **B)** Create independent spend variation (staggered budget flights/tests) or calibrate one channel with a randomized lift test (an informative prior from a real experiment).
   - **C)** Ignore the correlation because the model's total sales fit error (`RMSE`) is already very low.

<details>
<summary>Check answer</summary>

**Correct answer: B.** Low total fit error does **not** guarantee right channel attribution under collinearity—completely wrong splits produce nearly identical weekly fit error. You need new information: independent spend variation or experimental calibration (a lift test / geo-experiment).

</details>

## 5. Prompt for Your Real Data
> *Copy and apply on your own private marketing dataset (never commit real/client data to this repo):*
> "Load my weekly channel spend CSV for the past 12–24 months. Compute the correlation matrix between all paid channels' weekly spend, flag any pair with correlation above `0.70`, explain which seasonal or campaign habits caused them to move together, and suggest one practical budget-staggering or lift test to break the highest-risk pair."
