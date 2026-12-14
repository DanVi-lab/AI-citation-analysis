"""Deterministic features shared by data preparation and analysis."""

from collections.abc import Sequence

import numpy as np
import pandas as pd


def add_paper_features(papers: pd.DataFrame) -> pd.DataFrame:
    """Add descriptive features while retaining the original columns."""
    clean = papers.copy()
    authors = clean["authors_count"]
    countries = clean["countries_count"]
    institutions = clean["institutions_count"]

    clean["authors_group"] = pd.cut(
        authors.where(authors.gt(0)),
        bins=[0, 1, 3, 5, np.inf],
        labels=["1", "2–3", "4–5", "6+"],
    ).astype("string").fillna("Unknown")

    clean["missing_country_info"] = countries.isna() | countries.eq(0)
    clean["collaboration_type"] = "Unknown"
    clean.loc[countries.eq(1), "collaboration_type"] = "Single country"
    clean.loc[countries.gt(1), "collaboration_type"] = "International"

    # Zero institutions may indicate missing metadata.
    known_institutions = institutions.where(institutions.gt(0))
    clean["multi_institution"] = known_institutions.gt(1).astype("boolean")
    clean.loc[known_institutions.isna(), "multi_institution"] = pd.NA

    valid_authors = authors.where(authors.gt(0))
    clean["institutions_per_author"] = known_institutions / valid_authors
    clean["countries_per_author"] = countries.where(countries.gt(0)) / valid_authors

    # For plots and exploratory tests only.
    clean["log_citations"] = np.log1p(clean["cited_by_count"])
    return clean


def prepare_model_features(
    papers: pd.DataFrame, categorical_columns: Sequence[str]
) -> pd.DataFrame:
    """Prepare requested categories without fitting imputers or modifying clean data.

    Derive institution_group when requested; numeric missing values remain for
    imputers fitted within each model's training fold.
    """
    prepared = papers.copy()
    if "institution_group" in categorical_columns:
        prepared["institution_group"] = prepared["multi_institution"].map(
            {False: "Single institution", True: "Multiple institutions"}
        ).fillna("Unknown")
    for column in categorical_columns:
        prepared[column] = prepared[column].astype("string").fillna("Unknown").astype(str)
    return prepared
