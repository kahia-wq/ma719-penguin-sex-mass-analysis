"""Pytest suite for analysis_utils.py (including boundary and edge cases)."""

from pathlib import Path

import pandas as pd

from analysis_utils import (
    classify_mass_tier,
    compute_sex_mass_gap,
    summarize_group_masses,
)


def test_classify_mass_tier_boundary_and_missing() -> None:
    """Verify exact inclusive threshold (4500.0), below threshold, and missing values."""
    assert classify_mass_tier(4500.0) == "heavy"
    assert classify_mass_tier(4499.9) == "standard"
    assert classify_mass_tier(None) == "missing"
    assert classify_mass_tier(float("nan")) == "missing"


def test_summarize_group_masses_empty_and_single() -> None:
    """Verify edge cases: empty DataFrame and single-observation group."""
    empty_df = pd.DataFrame(columns=["species", "sex", "body_mass_g"])
    empty_res = summarize_group_masses(empty_df, ["species", "sex"])
    assert empty_res.empty
    assert list(empty_res.columns) == ["species", "sex", "count", "mean_g", "std_g", "median_g"]

    single_df = pd.DataFrame({"species": ["Adelie"], "sex": ["female"], "body_mass_g": [3450.0]})
    single_res = summarize_group_masses(single_df, ["species", "sex"])
    assert len(single_res) == 1
    assert single_res.loc[0, "count"] == 1
    assert single_res.loc[0, "mean_g"] == 3450.0
    assert single_res.loc[0, "median_g"] == 3450.0


def test_compute_sex_mass_gap_basic() -> None:
    """Verify male-female mean difference and percentage calculation on known values."""
    df = pd.DataFrame(
        {
            "species": ["Adelie"] * 4,
            "sex": ["male", "male", "female", "female"],
            "body_mass_g": [4000.0, 4200.0, 3500.0, 3700.0],
        }
    )
    gap = compute_sex_mass_gap(df, species="Adelie")
    assert gap == {
        "male_mean_g": 4100.0,
        "female_mean_g": 3600.0,
        "diff_g": 500.0,
        "pct_higher": 13.9,
    }


def test_compute_sex_mass_gap_missing_sex_returns_none() -> None:
    """Verify None is returned when one sex is completely absent."""
    df = pd.DataFrame(
        {
            "species": ["Gentoo", "Gentoo"],
            "sex": ["male", "male"],
            "body_mass_g": [5200.0, 5400.0],
        }
    )
    assert compute_sex_mass_gap(df, species="Gentoo") is None


def test_penguins_csv_male_heavier_across_all_species() -> None:
    """Verify on the real penguins.csv dataset that males outweigh females in every species."""
    csv_path = Path(__file__).with_name("penguins.csv")
    df = pd.read_csv(csv_path)
    overall = compute_sex_mass_gap(df)
    assert overall is not None
    assert overall["diff_g"] > 0

    for sp in ("Adelie", "Chinstrap", "Gentoo"):
        gap = compute_sex_mass_gap(df, species=sp)
        assert gap is not None
        assert gap["diff_g"] > 0
