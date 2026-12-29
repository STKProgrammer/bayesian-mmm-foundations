# Micro-Lesson 1.2 — Credible Intervals (Why `2.1–2.9` Beats "Exactly `2.5`")

## 1. The Idea in 2 Sentences
A single number ("ROAS = 2.5") hides how sure you are and can trick you into betting real budget on a risky channel.
In Bayesian MMM we report a **Credible Interval (`CrI`)**—the range of values where we expect the channel's true ROAS to fall with a stated probability (e.g., 95%).

## 2. Concrete Marketing Example
Two channels both show the exact same average **ROAS = 2.5**, and your break-even threshold is **1.5** (below `1.5` you lose money):
- **Google Search** (2 years of clean data): 95% `CrI` is **`2.11 – 2.89`** → loss risk **0.0%**. Safe to scale.
- **TikTok** (newly launched, noisy data): 95% `CrI` is **`0.30 – 4.62`** → loss risk **18.8%**. Could be a winner or burn cash; keep it on a test budget.

If a report only showed "**2.5**" for both channels, you would treat a safe bet and a risky gamble as identical.

## 3. Mini Python Script
Run [02_uncertainty_intervals.py](../02_guided_practice/02_uncertainty_intervals.py) (no external packages required):

```bash
python3 02_guided_practice/02_uncertainty_intervals.py
```

## 4. Mini-Exercise (Hands-on)
1. **Predict before running:** Open `02_guided_practice/02_uncertainty_intervals.py`, raise `BREAK_EVEN_ROAS` from `1.5` to `2.2` (tighter profit margin), and predict whether Channel A's loss risk stays `0%` or rises above `0%`. Run to verify.
2. **Simulate collecting more data:** Reset `BREAK_EVEN_ROAS = 1.5`, then lower `UNCERTAINTY_CHANNEL_B` from `1.1` to `0.3` (as if TikTok gathered a full year of clean data). Check how much narrower its 95% `CrI` becomes and what happens to its loss risk.
3. **Quick Check (A / B / C):** Your break-even threshold is `ROAS = 1.5`. Channel **X** has 95% `CrI` **`[2.0, 2.6]`** (mean `2.3`), while Channel **Y** has 95% `CrI` **`[0.6, 4.4]`** (mean `2.5`). Where do you put a large, safe budget for next month?
   - **A)** Channel **Y**, because its mean is higher (`2.5 > 2.3`).
   - **B)** Channel **X**, because its entire 95% interval sits safely above `1.5`, whereas **Y** carries real downside risk of losing money.
   - **C)** Either one—both means are above `1.5`, so the risk is identical.

<details>
<summary>Check answer</summary>

**Correct answer: B.** Even though Channel **Y** has a slightly higher average (`2.5`), its wide 95% credible interval (`[0.6, 4.4]`) stretches far below your `1.5` break-even point. Channel **X** (`[2.0, 2.6]`) is the safer place for a large budget, while **Y** fits a smaller test budget until you narrow its uncertainty.

</details>

## 5. Prompt for Your Real Data
> *Copy and apply on your own private marketing dataset (never commit real/client data to this repo):*
> "Using my weekly marketing CSV, take two channels (`[CHANNEL_A]` and `[CHANNEL_B]`) and my break-even threshold `ROAS = [BREAK_EVEN]`. Do not give me only average ROAS—estimate a 95% uncertainty interval for each channel's weekly ROAS and the probability of falling below `[BREAK_EVEN]`. Recommend which channel is safer for scaling and which one needs a smaller test budget."
