# Micro-Lesson 1.3: The Collinearity Trap (Search & Social Moving Together)
# Edit CORRELATION (try 0.95 vs 0.00) and re-run to see if the model can spot truth!
import math
import random

CORRELATION = 0.95       # 0.95 = scaled together in peaks; 0.00 = independent tests
TRUE_SEARCH_ROAS = 2.0   # Hidden true return of Search
TRUE_SOCIAL_ROAS = 1.2   # Hidden true return of Social

WEEKS = 104
NOISE = 30.0
random.seed(42)

# Simulate weekly Search spend, Social spend, and total Sales
data = []
for _ in range(WEEKS):
    z1, z2 = random.gauss(0, 1), random.gauss(0, 1)
    search = 50.0 + 15.0 * z1
    social = 50.0 + 15.0 * (CORRELATION * z1 + math.sqrt(1 - CORRELATION**2) * z2)
    sales = 500.0 + TRUE_SEARCH_ROAS * search + TRUE_SOCIAL_ROAS * social + random.gauss(0, NOISE)
    data.append((search, social, sales))

# Compare 3 guesses that all keep the exact same combined ROAS sum
guesses = [
    ("TRUE split ", TRUE_SEARCH_ROAS, TRUE_SOCIAL_ROAS),
    ("WRONG split", TRUE_SEARCH_ROAS + 1.0, TRUE_SOCIAL_ROAS - 1.0),
    ("FLIPPED    ", TRUE_SEARCH_ROAS - 1.2, TRUE_SOCIAL_ROAS + 1.2),
]

print(f"=== WEEKLY FIT ERROR AT CORRELATION = {CORRELATION:.2f} (lower = better fit) ===")
for label, b_search, b_social in guesses:
    mse = sum((y - (500.0 + b_search * x1 + b_social * x2)) ** 2 for x1, x2, y in data) / WEEKS
    print(f"{label} (Search={b_search:.1f}, Social={b_social:.1f})  ->  avg error: {math.sqrt(mse):5.2f}")
