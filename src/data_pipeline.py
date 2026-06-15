"""
Data Ingestion & Cleaning Pipeline
Handles loading, validation, outlier removal, and temporal alignment of raw datasets.
"""

import numpy as np
import pandas as pd


def load_consumption_data(filepath: str, date_col: str = "date") -> pd.DataFrame:
    """Load consumption CSV and parse dates."""
    df = pd.read_csv(filepath, parse_dates=[date_col])
    df = df.sort_values(date_col).reset_index(drop=True)
    df = df.set_index(date_col)
    return df


def remove_outliers_iqr(df: pd.DataFrame, columns: list, factor: float = 1.5) -> pd.DataFrame:
    """Replace IQR outliers with NaN for subsequent imputation."""
    df = df.copy()
    for col in columns:
        q1, q3 = df[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        lower, upper = q1 - factor * iqr, q3 + factor * iqr
        df.loc[(df[col] < lower) | (df[col] > upper), col] = np.nan
    return df


def impute_missing(df: pd.DataFrame, method: str = "linear") -> pd.DataFrame:
    """Interpolate missing values; forward/back fill residuals at edges."""
    df = df.interpolate(method=method)
    return df.ffill().bfill()


def align_to_monthly(df: pd.DataFrame) -> pd.DataFrame:
    """Resample irregular time-series to month-end frequency."""
    return df.resample("ME").mean()


def standardise_units(df: pd.DataFrame, conversions: dict) -> pd.DataFrame:
    """Apply unit conversion factors {column: multiplier}."""
    df = df.copy()
    for col, factor in conversions.items():
        if col in df.columns:
            df[col] = df[col] * factor
    return df


def run_pipeline(filepath: str, consumption_cols: list, unit_conversions: dict = None) -> pd.DataFrame:
    """End-to-end data preparation: load -> clean -> align -> impute."""
    df = load_consumption_data(filepath)
    df = remove_outliers_iqr(df, consumption_cols)
    df = align_to_monthly(df)
    df = impute_missing(df)
    if unit_conversions:
        df = standardise_units(df, unit_conversions)
    return df
