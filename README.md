# Climate Risk Assessment — TCFD Scenario Analysis
### Treeni Co. | Sustainability & ESG Risk Intelligence

> Predictive risk modeling and scenario analysis aligned with [Task Force on Climate-related Financial Disclosures (TCFD)](https://www.fsb-tcfd.org/) recommendations.

---

## Overview

This project delivers a full-stack climate risk assessment framework that quantifies financial exposure across three IPCC-aligned warming scenarios. It combines time-series forecasting, Monte Carlo simulation, and interactive dashboarding to help organizations understand and act on climate-related risks — from boardroom strategy to operational planning.

**Key outcomes:**
- Improved leadership forecasting accuracy by **25%** through interactive Power BI dashboards
- Contributed to **15% reduction** in operational risk exposure via data-driven policy recommendations
- Translated complex climate datasets into executive-level ESG insights and actionable mitigation strategies

---

## Climate Scenarios Modeled

| Scenario | Warming | Description |
|---|---|---|
| **S1 — High Emissions** | +4°C | Severe physical risks, major economic disruption, minimal policy action |
| **S2 — Moderate Transition** | +2–3°C | Gradual policy shifts, technology transition costs, stranded asset exposure |
| **S3 — Low Emissions** | +1.5°C | Aggressive decarbonization, rapid clean energy transition, carbon pricing |

Each scenario is modeled across **fuel**, **water**, and **energy consumption** metrics, with Monte Carlo simulation capturing uncertainty bands.

---

## Repository Structure

\`\`\`
Treeni-Co.-Risk-Assessment/
├── data/
│   ├── raw/                    # Source datasets
│   └── processed/              # Cleaned & feature-engineered outputs
├── notebooks/
│   ├── 01_employee_forecasting_EC4.ipynb
│   ├── 02_multivariate_forecasting_kodathi.ipynb
│   ├── 03_monte_carlo_simulation.ipynb
│   └── 04_risk_scoring.ipynb
├── src/
│   ├── data_pipeline.py
│   ├── feature_engineering.py
│   ├── scenario_engine.py
│   ├── monte_carlo.py
│   ├── risk_scoring.py
│   └── visualizations.py
├── dashboards/                 # Power BI dashboard files
├── reports/
├── requirements.txt
└── README.md
\`\`\`

---

## Core Technical Components

### 1. Employee & Consumption Forecasting (notebooks 01 & 02)
- Cleaned and preprocessed real electricity consumption and workforce datasets across Bangalore sites
- Performed seasonal decomposition, ADF stationarity tests, ACF/PACF analysis
- Compared ARIMA, SARIMA, ETS (Holt-Winters), XGBoost, and Random Forest models
- Applied 60-month recursive forecasting (2025–2030) with seat capacity constraints
- Built rule-based assumption modelling using quarterly business hiring logic

### 2. Data Pipeline & Cleaning (src/data_pipeline.py)
- IQR-based outlier detection, missing value imputation, temporal alignment
- Monthly resampling and unit standardisation across sites

### 3. Feature Engineering (src/feature_engineering.py)
- Lag features (3, 6, 12-month), rolling statistics, carbon intensity ratios, water stress index
- Year-over-year growth rates per metric

### 4. Monte Carlo Simulation (src/monte_carlo.py)
- 10,000 simulation paths per scenario per metric (Geometric Brownian Motion)
- P10 / P50 / P90 confidence intervals for financial impact estimates

### 5. Risk Scoring Engine (src/risk_scoring.py)
- Composite Climate Risk Index: physical risk + transition risk + ESG compliance gap
- Scored by business unit across all three warming scenarios

### 6. Power BI Dashboards
- ESG Compliance Tracker, Scenario Comparison View, Consumption Trend Analysis, Risk Heatmap

---

## TCFD Alignment

| TCFD Pillar | Implementation |
|---|---|
| **Governance** | Risk ownership mapped to leadership roles; board-level KPI dashboard |
| **Strategy** | Three scenario analyses across short-, medium-, and long-term horizons |
| **Risk Management** | Composite risk index integrated into operational decision-making |
| **Metrics & Targets** | ESG KPIs tracked across fuel, water, and energy; reduction targets modeled |

---

## Stack

| Layer | Tools |
|---|---|
| Data Processing | Python, Pandas, NumPy |
| Machine Learning | Scikit-learn, XGBoost |
| Time-Series | Statsmodels (ARIMA, SARIMA, ETS) |
| Simulation | NumPy (Monte Carlo) |
| Visualization | Matplotlib, Seaborn, Plotly, Power BI |

---

## Getting Started

\`\`\`bash
git clone https://github.com/desair2003/Treeni-Co.-Risk-Assessment.git
cd Treeni-Co.-Risk-Assessment
pip install -r requirements.txt
jupyter notebook notebooks/
\`\`\`
