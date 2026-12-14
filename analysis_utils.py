"""Reusable helper functions for the Palmer Penguins body-mass analysis."""

from __future__ import annotations

import math
from typing import Optional

import pandas as pd


def classify_mass_tier(mass_g: Optional[float], threshold_g: float = 4500.0) -> str:
    """Classify a penguin's body mass (g) into 'heavy', 'standard', or 'missing'.

    Args:
        mass_g: Body mass in grams, or None/NaN if missing.
        threshold_g: Inclusive cutoff in grams for the 'heavy' tier.

    Returns:
        'missing' when mass_g is None or NaN, 'heavy' when mass_g >= threshold_g,
        and 'standard' otherwise.
    """
    if mass_g is None or (isinstance(mass_g, float) and math.isnan(mass_g)) or pd.isna(mass_g):
        return "missing"
    return "heavy" if float(mass_g) >= threshold_g else "standard"


def summarize_group_masses(df: pd.DataFrame, group_cols: list[str]) -> pd.DataFrame:
    """Compute count, mean, std, and median of body_mass_g by grouping columns.

    Rows with missing grouping values or missing body_mass_g are excluded before
    aggregation so group statistics are computed on complete observations only.

    Args:
        df: Input DataFrame containing `body_mass_g` and `group_cols`.
        group_cols: Column names to group by (e.g., ['species', 'sex']).

    Returns:
        DataFrame with `group_cols` plus ['count', 'mean_g', 'std_g', 'median_g'].
    """
    expected_cols = [*group_cols, "count", "mean_g", "std_g", "median_g"]
    clean = df.dropna(subset=[*group_cols, "body_mass_g"])
    if clean.empty:
        return pd.DataFrame(columns=expected_cols)

    grouped = (
        clean.groupby(group_cols, as_index=False)["body_mass_g"]
        .agg(count="count", mean_g="mean", std_g="std", median_g="median")
    )
    for col in ("mean_g", "std_g", "median_g"):
        grouped[col] = grouped[col].round(1)
    return grouped


def compute_sex_mass_gap(
    df: pd.DataFrame, species: Optional[str] = None
) -> Optional[dict[str, float]]:
    """Compute the mean body-mass difference between male and female penguins.

    Args:
        df: DataFrame containing 'sex', 'body_mass_g', and (if filtered) 'species'.
        species: Optional species name to filter on before computing the gap.

    Returns:
        Dictionary with keys 'male_mean_g', 'female_mean_g', 'diff_g', and
        'pct_higher', or None if either sex has no valid observations or
        female_mean_g <= 0.
    """
    sub = df if species is None else df[df["species"] == species]
    sub = sub.dropna(subset=["sex", "body_mass_g"])
    if sub.empty:
        return None

    sex_norm = sub["sex"].astype(str).str.strip().str.lower()
    males = sub.loc[sex_norm == "male", "body_mass_g"]
    females = sub.loc[sex_norm == "female", "body_mass_g"]
    if males.empty or females.empty:
        return None

    male_mean = float(males.mean())
    female_mean = float(females.mean())
    if female_mean <= 0:
        return None

    diff_g = male_mean - female_mean
    pct_higher = (diff_g / female_mean) * 100.0
    return {
        "male_mean_g": round(male_mean, 1),
        "female_mean_g": round(female_mean, 1),
        "diff_g": round(diff_g, 1),
        "pct_higher": round(pct_higher, 1),
    }
