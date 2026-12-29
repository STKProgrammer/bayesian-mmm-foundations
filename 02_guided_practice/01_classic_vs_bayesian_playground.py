"""Stage 1.1 Interactive Playground: Classical vs. Bayesian MMM on a 2D Grid.

Run from the repository root:
    uv run python 02_guided_practice/01_classic_vs_bayesian_playground.py

No external packages or manual matrix algebra required (standard library only).
We evaluate every candidate pair (Search ROAS, Social ROAS) on a simple 2D grid
and draw an ASCII probability map so you can *see* uncertainty directly.

How to experiment:
    1. Run with MODE = "guided" first to compare all 3 marketing scenarios.
    2. Switch MODE = "custom" below and change any knob in CUSTOM PLAYGROUND KNOBS.
"""

from __future__ import annotations

import math
import random
from dataclasses import dataclass

# =============================================================================
# CONTROL KNOBS — EDIT THESE TO EXPERIMENT
# =============================================================================

# Choose "guided" (runs all 3 core experiments) or "custom" (uses your knobs below).
MODE = "guided"

# --- CUSTOM PLAYGROUND KNOBS (active when MODE = "custom") ---
CUSTOM_NUM_WEEKS = 104              # 104 = 2 years of weekly data
CUSTOM_SPEND_CORRELATION = 0.94     # 0.00 = independent budgets; 0.94 = scaled together
CUSTOM_NOISE_LEVEL = 60.0           # Weekly random sales noise (higher = noisier market)
CUSTOM_TRUE_SEARCH_ROAS = 2.0       # True incremental sales per 1 currency unit on Search
CUSTOM_TRUE_SOCIAL_ROAS = 1.2       # True incremental sales per 1 currency unit on Social

# Optional Search lift-test calibration (set USE_LIFT_TEST = True to enable)
CUSTOM_USE_LIFT_TEST = False
CUSTOM_LIFT_TEST_MEAN = 2.0         # What the Search lift test reported (try 3.2 for bias!)
CUSTOM_LIFT_TEST_SD = 0.25          # Lift-test uncertainty (smaller = stronger trust)

# Optional hidden Black Friday / promo confounding (missing from the model!)
CUSTOM_HIDDEN_PROMO_WEEKS = 0       # Try 12 to simulate ~6 peak promo weeks per year
CUSTOM_PROMO_SALES_BOOST = 220.0    # Extra organic sales during promo weeks
CUSTOM_PROMO_SPEND_SPIKE = 35.0     # Extra Search & Social spend pushed during promo weeks

CUSTOM_RANDOM_SEED = 42             # Change seed to see how fragile a single OLS point is

# =============================================================================
# 2D GRID SETTINGS (each cell is one candidate pair of Search & Social ROAS)
# =============================================================================

GRID_MIN = -0.4
GRID_MAX = 4.0
GRID_STEP = 0.2
WEAK_PRIOR_MEAN = 1.0               # Neutral starting point when we have no lift test
WEAK_PRIOR_SD = 2.5                 # Wide bell curve -> lets the data speak


@dataclass(frozen=True)
class ScenarioConfig:
    """Parameters defining one synthetic marketing world + model prior setup."""

    title: str
    story: str
    num_weeks: int = 104
    spend_correlation: float = 0.94
    noise_level: float = 60.0
    true_search_roas: float = 2.0
    true_social_roas: float = 1.2
    use_lift_test: bool = False
    lift_test_mean: float = 2.0
    lift_test_sd: float = 0.25
    hidden_promo_weeks: int = 0
    promo_sales_boost: float = 220.0
    promo_spend_spike: float = 35.0
    seed: int = 42


def make_grid(low: float, high: float, step: float) -> list[float]:
    """Build evenly spaced candidate ROAS values."""
    count = round((high - low) / step) + 1
    return [round(low + i * step, 4) for i in range(count)]


def simulate_marketing_data(
    cfg: ScenarioConfig,
) -> tuple[list[float], list[float], list[float], float]:
    """Generate synthetic weekly Search spend, Social spend, and Sales with known truth."""
    rng = random.Random(cfg.seed)
    base_sales = 500.0
    avg_spend = 50.0
    spend_sd = 15.0

    # Pick which weeks are unobserved Black Friday / seasonal promo peaks.
    promo_indices = set()
    if cfg.hidden_promo_weeks > 0:
        promo_indices = set(
            rng.sample(range(cfg.num_weeks), min(cfg.hidden_promo_weeks, cfg.num_weeks))
        )

    search_spend: list[float] = []
    social_spend: list[float] = []
    sales: list[float] = []

    rho = max(-0.99, min(0.99, cfg.spend_correlation))
    for week in range(cfg.num_weeks):
        z1 = rng.gauss(0.0, 1.0)
        z2 = rng.gauss(0.0, 1.0)
        x_search = max(5.0, avg_spend + spend_sd * z1)
        x_social = max(
            5.0,
            avg_spend + spend_sd * (rho * z1 + math.sqrt(1.0 - rho * rho) * z2),
        )

        # In promo weeks, both organic demand and ad spend jump at the same time.
        promo_sales = 0.0
        if week in promo_indices:
            x_search += cfg.promo_spend_spike
            x_social += cfg.promo_spend_spike
            promo_sales = cfg.promo_sales_boost

        noise = rng.gauss(0.0, cfg.noise_level)
        y = (
            base_sales
            + cfg.true_search_roas * x_search
            + cfg.true_social_roas * x_social
            + promo_sales
            + noise
        )
        search_spend.append(x_search)
        social_spend.append(x_social)
        sales.append(y)

    # Compute actual sample correlation between Search and Social spend.
    mean_1 = sum(search_spend) / cfg.num_weeks
    mean_2 = sum(social_spend) / cfg.num_weeks
    cov_12 = sum(
        (a - mean_1) * (b - mean_2) for a, b in zip(search_spend, social_spend)
    )
    sd_1 = math.sqrt(sum((a - mean_1) ** 2 for a in search_spend))
    sd_2 = math.sqrt(sum((b - mean_2) ** 2 for b in social_spend))
    empirical_corr = cov_12 / (sd_1 * sd_2) if sd_1 > 0 and sd_2 > 0 else 0.0

    return search_spend, social_spend, sales, empirical_corr


def log_bell_curve(value: float, mean: float, sd: float) -> float:
    """Log-density (up to an additive constant) of a Normal bell curve."""
    return -0.5 * ((value - mean) / sd) ** 2


def evaluate_2d_grid(
    search_spend: list[float],
    social_spend: list[float],
    sales: list[float],
    cfg: ScenarioConfig,
    grid: list[float],
) -> tuple[list[list[float]], tuple[float, float]]:
    """Score every (Search ROAS, Social ROAS) grid pair via Likelihood and Bayes' rule.

    We center sales and spend around their weekly averages so the baseline intercept
    cancels out cleanly and we only need a 2D grid (no matrix inversion needed!).
    """
    n = len(sales)
    y_mean = sum(sales) / n
    x1_mean = sum(search_spend) / n
    x2_mean = sum(social_spend) / n

    y_c = [y - y_mean for y in sales]
    x1_c = [x - x1_mean for x in search_spend]
    x2_c = [x - x2_mean for x in social_spend]

    best_sse = float("inf")
    ols_pair = (0.0, 0.0)
    log_post: list[list[float]] = []

    for b_social in grid:
        row_log_post: list[float] = []
        for b_search in grid:
            # 1. Data fit: Sum of Squared Errors (how well this pair explains weekly sales).
            sse = 0.0
            for yt, x1t, x2t in zip(y_c, x1_c, x2_c):
                err = yt - (b_search * x1t + b_social * x2t)
                sse += err * err

            if sse < best_sse:
                best_sse = sse
                ols_pair = (b_search, b_social)

            # 2. Likelihood: smaller squared error = higher probability of seeing these data.
            log_lik = -0.5 * sse / (cfg.noise_level**2)

            # 3. Prior: weak neutral bell curve unless we have a Search lift test.
            if cfg.use_lift_test:
                log_prior_search = log_bell_curve(
                    b_search, cfg.lift_test_mean, cfg.lift_test_sd
                )
            else:
                log_prior_search = log_bell_curve(
                    b_search, WEAK_PRIOR_MEAN, WEAK_PRIOR_SD
                )
            log_prior_social = log_bell_curve(
                b_social, WEAK_PRIOR_MEAN, WEAK_PRIOR_SD
            )

            # 4. Bayes' rule in log space: log_posterior = log_likelihood + log_prior.
            row_log_post.append(log_lik + log_prior_search + log_prior_social)
        log_post.append(row_log_post)

    # Convert log-scores to clean probabilities that sum to 1.0 (100%) across the 2D grid.
    max_lp = max(val for row in log_post for val in row)
    raw_weights = [[math.exp(val - max_lp) for val in row] for row in log_post]
    total_weight = sum(val for row in raw_weights for val in row)
    probs = [[val / total_weight for val in row] for row in raw_weights]

    return probs, ols_pair


def summarize_marginal(grid: list[float], marginal_probs: list[float]) -> tuple[float, float, float]:
    """Return (posterior_mean, lower_95_cri, upper_95_cri) from a 1D probability vector."""
    mean = sum(val * p for val, p in zip(grid, marginal_probs))
    cumulative = 0.0
    low_95 = grid[0]
    high_95 = grid[-1]
    found_low = False
    for val, p in zip(grid, marginal_probs):
        cumulative += p
        if not found_low and cumulative >= 0.025:
            low_95 = val
            found_low = True
        if cumulative >= 0.975:
            high_95 = val
            break
    return mean, low_95, high_95


def nearest_index(grid: list[float], target: float) -> int:
    """Find the grid cell index closest to a target ROAS value."""
    return min(range(len(grid)), key=lambda i: abs(grid[i] - target))


def render_ascii_heatmap(
    grid: list[float],
    probs: list[list[float]],
    true_pair: tuple[float, float],
    ols_pair: tuple[float, float],
) -> str:
    """Draw a compact 2D ASCII probability map (X = Search ROAS, Y = Social ROAS)."""
    palette = " .:+*#"
    peak = max(val for row in probs for val in row)

    true_x = nearest_index(grid, true_pair[0])
    true_y = nearest_index(grid, true_pair[1])
    ols_x = nearest_index(grid, ols_pair[0])
    ols_y = nearest_index(grid, ols_pair[1])

    lines: list[str] = []
    lines.append("  Social ROAS (Y) vs. Search ROAS (X)  [T=True, O=OLS best point, @=T&O match]")
    lines.append("  Density: ' ' low -> '.' -> ':' -> '+' -> '*' -> '#' highest posterior probability")

    # Print top-to-bottom so higher Social ROAS appears at the top.
    for row_idx in range(len(grid) - 1, -1, -1):
        y_val = grid[row_idx]
        y_label = f"{y_val:4.1f} |" if row_idx % 2 == 0 else "     |"
        chars: list[str] = []
        for col_idx in range(len(grid)):
            is_true = col_idx == true_x and row_idx == true_y
            is_ols = col_idx == ols_x and row_idx == ols_y
            if is_true and is_ols:
                chars.append("@ ")
            elif is_true:
                chars.append("T ")
            elif is_ols:
                chars.append("O ")
            else:
                rel = probs[row_idx][col_idx] / peak if peak > 0 else 0.0
                shade_idx = min(len(palette) - 1, int(rel * len(palette)))
                chars.append(palette[shade_idx] + " ")
        lines.append(f"{y_label} {''.join(chars)}")

    axis_line = "     +" + "--" * len(grid)
    lines.append(axis_line)

    # X-axis tick labels every 4 cells.
    tick_row = [" "] * (2 * len(grid) + 4)
    for col_idx in range(0, len(grid), 4):
        lbl = f"{grid[col_idx]:.1f}"
        pos = col_idx * 2
        for k, ch in enumerate(lbl):
            if pos + k < len(tick_row):
                tick_row[pos + k] = ch
    lines.append("       " + "".join(tick_row).rstrip())
    lines.append("                       Search ROAS (X)")
    return "\n".join(lines)


def run_scenario(cfg: ScenarioConfig, grid: list[float]) -> None:
    """Simulate one scenario, run Classical + Bayesian 2D grid, and print results."""
    search_spend, social_spend, sales, emp_corr = simulate_marketing_data(cfg)
    probs, ols_pair = evaluate_2d_grid(search_spend, social_spend, sales, cfg, grid)

    # Marginal probability for Search (sum down columns) and Social (sum across rows).
    n_grid = len(grid)
    search_marg = [sum(probs[r][c] for r in range(n_grid)) for c in range(n_grid)]
    social_marg = [sum(probs[r][c] for c in range(n_grid)) for r in range(n_grid)]

    s_mean, s_lo, s_hi = summarize_marginal(grid, search_marg)
    f_mean, f_lo, f_hi = summarize_marginal(grid, social_marg)

    # Posterior probability that Search truly beats Social.
    prob_search_wins = sum(
        probs[r][c]
        for r in range(n_grid)
        for c in range(n_grid)
        if grid[c] > grid[r]
    )

    print("=" * 78)
    print(f"{cfg.title}")
    print(f"Story: {cfg.story}")
    print(
        f"Data: {cfg.num_weeks} weeks | sample corr(Search, Social) = {emp_corr:+.2f} "
        f"| noise = {cfg.noise_level:.0f} | hidden promo weeks = {cfg.hidden_promo_weeks}"
    )
    if cfg.use_lift_test:
        print(
            f"Prior: Search lift test N({cfg.lift_test_mean:.2f}, {cfg.lift_test_sd:.2f}^2); "
            f"Social stays weakly informative N({WEAK_PRIOR_MEAN:.1f}, {WEAK_PRIOR_SD:.1f}^2)"
        )
    else:
        print(
            f"Prior: Weakly informative N({WEAK_PRIOR_MEAN:.1f}, {WEAK_PRIOR_SD:.1f}^2) "
            "on both channels (no lift test)"
        )
    print("-" * 78)
    print(render_ascii_heatmap(grid, probs, (cfg.true_search_roas, cfg.true_social_roas), ols_pair))
    print("-" * 78)
    print(
        f"True ROAS (hidden ground truth):   Search = {cfg.true_search_roas:.2f}  |  "
        f"Social = {cfg.true_social_roas:.2f}"
    )
    print(
        f"Classical OLS (1 point on grid):   Search = {ols_pair[0]:.2f}  |  "
        f"Social = {ols_pair[1]:.2f}   (no map of the trade-off!)"
    )
    print(
        f"Bayesian Posterior (mean + 95% CrI): "
        f"Search = {s_mean:.2f} [{s_lo:.2f}, {s_hi:.2f}]  |  "
        f"Social = {f_mean:.2f} [{f_lo:.2f}, {f_hi:.2f}]"
    )
    print(
        f"Decision odds P(Search ROAS > Social ROAS | data): {prob_search_wins * 100:.1f}%"
    )
    print()


def build_guided_scenarios() -> list[ScenarioConfig]:
    """Return the three structured teaching comparisons for Stage 1.1."""
    return [
        ScenarioConfig(
            title="EXPERIMENT 1A — Correlated Budgets (Real-World Peak Scaling)",
            story="Search and Social budgets move up and down together (corr ~ 0.94).",
            spend_correlation=0.94,
            seed=42,
        ),
        ScenarioConfig(
            title="EXPERIMENT 1B — Independent Budgets (Staggered Channel Flights)",
            story="Same true ROAS, but Search and Social are varied independently (corr ~ 0.00).",
            spend_correlation=0.0,
            seed=42,
        ),
        ScenarioConfig(
            title="EXPERIMENT 2A — Correlated Budgets + GOOD Search Lift Test",
            story="Budgets stay correlated (0.94), but an experiment anchors Search near 2.0 +/- 0.25.",
            spend_correlation=0.94,
            use_lift_test=True,
            lift_test_mean=2.0,
            lift_test_sd=0.25,
            seed=42,
        ),
        ScenarioConfig(
            title="EXPERIMENT 2B — Correlated Budgets + BIASED Search Lift Test",
            story="Flawed platform attribution claims Search ROAS is 3.2 +/- 0.25 (true = 2.0).",
            spend_correlation=0.94,
            use_lift_test=True,
            lift_test_mean=3.2,
            lift_test_sd=0.25,
            seed=42,
        ),
        ScenarioConfig(
            title="EXPERIMENT 3 — Hidden Black Friday / Unobserved Promo Confounding",
            story="12 promo weeks boost organic sales (+220) AND ad spend (+35), but promo is omitted!",
            spend_correlation=0.20,
            hidden_promo_weeks=12,
            promo_sales_boost=220.0,
            promo_spend_spike=35.0,
            seed=42,
        ),
    ]


def main() -> None:
    grid = make_grid(GRID_MIN, GRID_MAX, GRID_STEP)
    if MODE == "guided":
        for scenario in build_guided_scenarios():
            run_scenario(scenario, grid)
    elif MODE == "custom":
        custom_cfg = ScenarioConfig(
            title="CUSTOM PLAYGROUND RUN",
            story="Your custom knob settings from the top of the file.",
            num_weeks=CUSTOM_NUM_WEEKS,
            spend_correlation=CUSTOM_SPEND_CORRELATION,
            noise_level=CUSTOM_NOISE_LEVEL,
            true_search_roas=CUSTOM_TRUE_SEARCH_ROAS,
            true_social_roas=CUSTOM_TRUE_SOCIAL_ROAS,
            use_lift_test=CUSTOM_USE_LIFT_TEST,
            lift_test_mean=CUSTOM_LIFT_TEST_MEAN,
            lift_test_sd=CUSTOM_LIFT_TEST_SD,
            hidden_promo_weeks=CUSTOM_HIDDEN_PROMO_WEEKS,
            promo_sales_boost=CUSTOM_PROMO_SALES_BOOST,
            promo_spend_spike=CUSTOM_PROMO_SPEND_SPIKE,
            seed=CUSTOM_RANDOM_SEED,
        )
        run_scenario(custom_cfg, grid)
    else:
        raise ValueError("MODE must be 'guided' or 'custom'.")


if __name__ == "__main__":
    main()
