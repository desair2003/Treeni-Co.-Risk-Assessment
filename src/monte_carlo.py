"""
Monte Carlo Simulation Engine
Produces probabilistic risk distributions for each metric x scenario combination.
"""

import numpy as np
import pandas as pd


def run_simulation(
    baseline: float,
    annual_growth_rate: float,
    volatility: float,
    horizon_years: int = 10,
    n_simulations: int = 10_000,
    random_seed: int = 42,
) -> np.ndarray:
    """
    Simulate future values via Geometric Brownian Motion.
    Returns array of shape (n_simulations, horizon_years).
    """
    rng = np.random.default_rng(random_seed)
    dt = 1.0
    drift = annual_growth_rate - 0.5 * volatility ** 2
    shocks = rng.normal(0, volatility * np.sqrt(dt), size=(n_simulations, horizon_years))
    log_returns = drift * dt + shocks
    paths = baseline * np.exp(np.cumsum(log_returns, axis=1))
    return paths


def summarise_paths(paths: np.ndarray, years: list) -> pd.DataFrame:
    """Return P10 / P50 / P90 summary across simulation paths."""
    percentiles = np.percentile(paths, [10, 50, 90], axis=0)
    return pd.DataFrame(
        {
            "year": years,
            "P10": percentiles[0],
            "P50": percentiles[1],
            "P90": percentiles[2],
        }
    )


def scenario_simulation(scenario_params: dict, metrics: dict, horizon_years: int = 10) -> dict:
    """
    Run Monte Carlo simulation for all metrics under a single scenario.
    Returns dict of {metric_name: summary DataFrame}.
    """
    years = list(range(1, horizon_years + 1))
    results = {}
    for metric_name, meta in metrics.items():
        growth = meta.get("annual_growth_rate", 0.02) * scenario_params["energy_cost_escalation"] / 0.03
        paths = run_simulation(
            baseline=meta["baseline"],
            annual_growth_rate=growth,
            volatility=meta["volatility"],
            horizon_years=horizon_years,
        )
        results[metric_name] = summarise_paths(paths, years)
    return results
