# Micro-Lesson 1.1 — Classical MMM vs. Bayesian MMM (Prior + New Data)

## 1. The Idea in 2 Sentences
**MMM (Marketing Mix Modeling)** estimates how much revenue each marketing channel drives using aggregated weekly spend and sales data.
The difference between **Classical** and **Bayesian** is simple: a **Classical** model looks *only* at the new data, while a **Bayesian** model blends what you already knew (**Prior**) with the new data so you do not overreact to short-term noise.

## 2. Concrete Marketing Example
You manage **Google Search** campaigns. A past experiment showed Search returns about **2.0 in sales per 1.0 spent** (`ROAS = 2.0`). That starting knowledge is your **Prior**.
Over the last **4 weeks**, results look unusually hot at **ROAS = 3.5**.
- **Classical model:** ignores the past test and shouts *"ROAS is 3.5 — double the budget now!"*
- **Bayesian model:** weighs both sources. Four weeks are too short to override a solid prior, so it updates cautiously to **2.43**. If `3.5` holds for **50 weeks**, the new data win and the Bayesian estimate moves up to **3.25**.

## 3. Mini Python Script
Run [01_classic_vs_bayesian.py](../02_guided_practice/01_classic_vs_bayesian.py) (no external packages required):

```bash
python3 02_guided_practice/01_classic_vs_bayesian.py
```

## 4. Mini-Exercise (Hands-on)
1. **Predict before running:** Open `02_guided_practice/01_classic_vs_bayesian.py`, change `NEW_WEEKS = 4` to `NEW_WEEKS = 50`, and predict whether the Bayesian ROAS will stay closer to `2.0` or move above `3.0`. Run the script to check.
2. **Test a weak prior:** Set `NEW_WEEKS = 4` back, then lower `PRIOR_WEIGHT = 10` to `2` (simulating a noisy, weak past test). Observe how much closer Bayesian moves toward Classical.
3. **Quick Check (A / B / C):** You have a solid past test (`Prior = 2.0`), and over the last **2 weeks** the channel shows `ROAS = 4.5`. What does a **Bayesian** model do compared to a **Classical** model?
   - **A)** Same as Classical: jumps straight to `4.5`, ignoring the past test.
   - **B)** Stays frozen at `2.0` forever, no matter how many new weeks arrive.
   - **C)** Moves slightly up from `2.0` toward `4.5`, staying cautious until more weeks of evidence accumulate.

<details>
<summary>Check answer</summary>

**Correct answer: C.** With only 2 new weeks (`NEW_WEEKS = 2`, `PRIOR_WEIGHT = 10`), the Bayesian estimate is `(2.0 * 10 + 4.5 * 2) / 12 = 2.42` — it updates in the direction of the new data without overreacting to 2 noisy weeks.

*(Optional formula)*: $p(\text{ROAS} \mid \text{data}) \propto p(\text{data} \mid \text{ROAS}) \cdot p(\text{ROAS})$ — plain text: `posterior proportional_to likelihood * prior`, which for a normal mean becomes `roas_bayesian = (prior * prior_weight + new_data * new_weeks) / (prior_weight + new_weeks)`.

</details>

## 5. Prompt for Your Real Data
> *Copy and apply on your own private marketing dataset (never commit real/client data to this repo):*
> "Look at my weekly spend and revenue CSV for `[CHANNEL_NAME]`. Compare the historical average ROAS from the past 6–12 months (`Prior`) against the last 4 weeks (`New data`). Compute both the Classical estimate (last 4 weeks only) and a simple precision-weighted Bayesian update, explain how much weight each source gets, and flag whether 4 weeks is enough evidence to change budget."
