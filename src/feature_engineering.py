"""
Feature Engineering Pipeline
Constructs climate-risk features from cleaned consumption and climate datasets.
"""

import pandas as pd
import numpy as np


def add_lag_features(df: pd.DataFrame, columns: list, lags: list = [3, 6, 12]) -> pd.DataFrame:
    """Add lag features for specified columns and lag periods (months)."""
    df = df.copy()
    for col in columns:
        for lag in lags:
            df[f"{col}_lag{lag}m"] = df[col].shift(lag)
    return df


def add_rolling_stats(df: pd.DataFrame, columns: list, windows: list = [3, 6, 12]) -> pd.DataFrame:
    """Add rolling mean and standard deviation features."""
    df = df.copy()
    for col in columns:
        for w in windows:
            df[f"{col}_roll_mean_{w}m"] = df[col].rolling(window=w).mean()
            df[f"{col}_roll_std_{w}m"] = df[col].rolling(window=w).std()
    return df


def add_carbon_intensity(df: pd.DataFrame, fuel_col: str, output_col: str) -> pd.DataFrame:
    """Carbon intensity = fuel consumption / operational output, normalised to benchmark."""
    df = df.copy()
    raw_intensity = df[fuel_col] / df[output_col].replace(0, np.nan)
    benchmark = raw_intensity.median()
    df["carbon_intensity_ratio"] = raw_intensity / benchmark
    return df


def add_water_stress_index(df: pd.DataFrame, water_col: str, precip_col: str) -> pd.DataFrame:
    """Water stress = consumption / precipitation (normalised z-score)."""
    df = df.copy()
    raw_stress = df[water_col] / df[precip_col].replace(0, np.nan)
    df["water_stress_index"] = (raw_stress - raw_stress.mean()) / raw_stress.std()
    return df


def add_yoy_growth(df: pd.DataFrame, columns: list) -> pd.DataFrame:
    """Year-over-year percentage change for each metric."""
    df = df.copy()
    for col in columns:
        df[f"{col}_yoy_pct"] = df[col].pct_change(periods=12) * 100
    return df


def build_feature_matrix(df: pd.DataFrame, consumption_cols: list, output_col: str, precip_col: str) -> pd.DataFrame:
    """Apply full feature engineering pipeline and return enriched DataFrame."""
    df = add_lag_features(df, consumption_cols)
    df = add_rolling_stats(df, consumption_cols)
    df = add_yoy_growth(df, consumption_cols)
    if "fuel_consumption" in consumption_cols:
        df = add_carbon_intensity(df, "fuel_consumption", output_col)
    if "water_consumption" in consumption_cols:
        df = add_water_stress_index(df, "water_consumption", precip_col)
    return df.dropna()
