"""
Climate Risk Scoring Engine
Computes composite Physical Risk, Transition Risk, and ESG Compliance scores.
"""

import numpy as np
import pandas as pd


PHYSICAL_RISK_WEIGHTS = {
    "heat_stress": 0.30,
    "flood_exposure": 0.25,
    "water_scarcity": 0.25,
    "supply_chain_disruption": 0.20,
}

TRANSITION_RISK_WEIGHTS = {
    "policy_risk": 0.35,
    "technology_risk": 0.25,
    "market_risk": 0.25,
    "reputational_risk": 0.15,
}


def physical_risk_score(heat: float, flood: float, water: float, supply: float) -> float:
    """Weighted physical risk score in [0, 10]."""
    components = {
        "heat_stress": heat,
        "flood_exposure": flood,
        "water_scarcity": water,
        "supply_chain_disruption": supply,
    }
    return sum(PHYSICAL_RISK_WEIGHTS[k] * v for k, v in components.items())


def transition_risk_score(policy: float, tech: float, market: float, reputational: float) -> float:
    """Weighted transition risk score in [0, 10]."""
    components = {
        "policy_risk": policy,
        "technology_risk": tech,
        "market_risk": market,
        "reputational_risk": reputational,
    }
    return sum(TRANSITION_RISK_WEIGHTS[k] * v for k, v in components.items())


def esg_compliance_gap(actuals: dict, targets: dict) -> pd.DataFrame:
    """Compute gap between actual ESG metrics and targets."""
    rows = []
    for metric in targets:
        actual = actuals.get(metric, np.nan)
        target = targets[metric]
        gap_pct = ((actual - target) / target) * 100 if target != 0 else np.nan
        rows.append(
            {
                "metric": metric,
                "actual": actual,
                "target": target,
                "gap_pct": gap_pct,
                "compliant": actual <= target if not np.isnan(actual) else False,
            }
        )
    return pd.DataFrame(rows)


def composite_risk_index(physical: float, transition: float, esg_gap_mean: float) -> float:
    """Overall Climate Risk Index (0-10). Weights: 40% physical, 40% transition, 20% ESG gap."""
    esg_penalty = min(abs(esg_gap_mean) / 10, 10)
    return round(0.40 * physical + 0.40 * transition + 0.20 * esg_penalty, 2)
