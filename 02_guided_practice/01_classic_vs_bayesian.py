# Micro-Lesson 1.1: Classical MMM vs. Bayesian MMM (Prior + New Data)
# Edit the 3 variables below and re-run to see the balance shift!

PRIOR_ROAS = 2.0       # What you already knew from a past lift test (Prior)
NEW_DATA_ROAS = 3.5    # What the latest weeks of data show (New data)
NEW_WEEKS = 4          # Try: 2, 4, 20, or 50 weeks!

# Strength of the past test (equivalent to 10 weeks of data)
PRIOR_WEIGHT = 10

# 1. CLASSICAL estimate: ignores history and trusts new data 100%
classical_roas = NEW_DATA_ROAS

# 2. BAYESIAN estimate: blends Prior and New Data weighted by evidence
total_weight = PRIOR_WEIGHT + NEW_WEEKS
bayesian_roas = (
    PRIOR_ROAS * PRIOR_WEIGHT + NEW_DATA_ROAS * NEW_WEEKS
) / total_weight

prior_share = (PRIOR_WEIGHT / total_weight) * 100
data_share = (NEW_WEEKS / total_weight) * 100

print("=== RESULT: CLASSICAL vs. BAYESIAN ===")
print(f"Prior (past test):      ROAS = {PRIOR_ROAS:.2f}  (weight: {prior_share:.0f}%)")
print(f"New data ({NEW_WEEKS:2d} weeks):     ROAS = {NEW_DATA_ROAS:.2f}  (weight: {data_share:.0f}%)")
print("-" * 44)
print(f"CLASSICAL estimate:     ROAS = {classical_roas:.2f}  (ignores history)")
print(f"BAYESIAN estimate:      ROAS = {bayesian_roas:.2f}  (blends both sources)")
