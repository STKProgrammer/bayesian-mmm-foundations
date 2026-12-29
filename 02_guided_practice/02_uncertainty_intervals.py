# Micro-Lesson 1.2: Why "2.1-2.9" Beats "Exactly 2.5" (Credible Interval)
# Edit the 3 variables below and re-run to see how decision risk changes!
import random

BREAK_EVEN_ROAS = 1.5        # Below this ROAS you lose money (margin floor)
UNCERTAINTY_CHANNEL_A = 0.2  # Mature channel (e.g., Search): low noise
UNCERTAINTY_CHANNEL_B = 1.1  # New channel (e.g., TikTok): high noise

MEAN_ROAS = 2.5              # Both channels have the exact same average!
SIMULATIONS = 5000
random.seed(42)

draws_a = sorted(random.gauss(MEAN_ROAS, UNCERTAINTY_CHANNEL_A) for _ in range(SIMULATIONS))
draws_b = sorted(random.gauss(MEAN_ROAS, UNCERTAINTY_CHANNEL_B) for _ in range(SIMULATIONS))

# 95% Credible Interval bounds (trim 2.5% from each tail)
low = int(0.025 * SIMULATIONS)
high = int(0.975 * SIMULATIONS)

loss_risk_a = sum(r < BREAK_EVEN_ROAS for r in draws_a) / SIMULATIONS * 100
loss_risk_b = sum(r < BREAK_EVEN_ROAS for r in draws_b) / SIMULATIONS * 100

print(f"=== BOTH CHANNELS HAVE MEAN ROAS = {MEAN_ROAS:.2f} (break-even: {BREAK_EVEN_ROAS:.2f}) ===")
print(
    f"Channel A (safe):  95% CrI [{draws_a[low]:.2f}, {draws_a[high]:.2f}]"
    f"  | loss risk: {loss_risk_a:4.1f}%"
)
print(
    f"Channel B (risky): 95% CrI [{draws_b[low]:.2f}, {draws_b[high]:.2f}]"
    f"  | loss risk: {loss_risk_b:4.1f}%"
)
