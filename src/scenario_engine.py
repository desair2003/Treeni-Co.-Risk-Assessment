"""
TCFD Scenario Engine
Defines the three IPCC-aligned warming scenarios and their parameter sets.
"""

SCENARIOS = {
    "S1_High_Emissions": {
        "label": "High Emissions (4C)",
        "warming_target": 4.0,
        "carbon_price_2030": 20,
        "carbon_price_2040": 35,
        "physical_risk_multiplier": 1.8,
        "transition_risk_multiplier": 0.6,
        "energy_cost_escalation": 0.045,
        "water_stress_factor": 1.6,
        "regulatory_stringency": "low",
        "description": (
            "Minimal policy action; severe physical risks dominate. "
            "Asset damage, supply chain disruption, and water scarcity "
            "drive significant long-term cost increases."
        ),
    },
    "S2_Moderate_Transition": {
        "label": "Moderate Transition (2-3C)",
        "warming_target": 2.5,
        "carbon_price_2030": 75,
        "carbon_price_2040": 130,
        "physical_risk_multiplier": 1.2,
        "transition_risk_multiplier": 1.4,
        "energy_cost_escalation": 0.030,
        "water_stress_factor": 1.2,
        "regulatory_stringency": "medium",
        "description": (
            "Gradual policy shifts and technology transition. "
            "Carbon pricing and stranded asset exposure are primary risks; "
            "technology transition costs peak 2028-2032."
        ),
    },
    "S3_Low_Emissions": {
        "label": "Low Emissions (1.5C)",
        "warming_target": 1.5,
        "carbon_price_2030": 150,
        "carbon_price_2040": 250,
        "physical_risk_multiplier": 0.8,
        "transition_risk_multiplier": 1.8,
        "energy_cost_escalation": 0.015,
        "water_stress_factor": 0.9,
        "regulatory_stringency": "high",
        "description": (
            "Aggressive decarbonization and rapid clean energy transition. "
            "Early movers gain competitive advantage; long-term operational "
            "costs 22% lower than S1 baseline."
        ),
    },
}


def get_scenario(name: str) -> dict:
    """Return scenario parameters by key."""
    if name not in SCENARIOS:
        raise ValueError(f"Unknown scenario '{name}'. Choose from: {list(SCENARIOS)}")
    return SCENARIOS[name]


def list_scenarios() -> list:
    return list(SCENARIOS.keys())
