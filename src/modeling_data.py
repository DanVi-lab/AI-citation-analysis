"""Load the saved modeling split and validate predictions shared by S4 and S5."""

from collections.abc import Iterable, Sequence
from pathlib import Path

import numpy as np
import pandas as pd

from . import config


def load_model_data(
    clean_path: str | Path = config.CLEAN_DATA_PATH,
    split_path: str | Path = config.SPLIT_ASSIGNMENTS_PATH,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return train/test frames using notebook 01's saved assignments, without resplitting."""
    papers = pd.read_csv(clean_path)
    split = pd.read_csv(split_path, usecols=[config.ID_COLUMN, config.SPLIT_COLUMN])
    for name, frame in [("Dữ liệu sạch", papers), ("Bảng phân tập", split)]:
        ids = frame[config.ID_COLUMN]
        if ids.isna().any() or not ids.is_unique:
            raise ValueError(f"{name}: paper_id phải duy nhất và không thiếu.")
    if set(papers[config.ID_COLUMN]) != set(split[config.ID_COLUMN]):
        raise ValueError("Dữ liệu sạch và bảng phân tập phải có cùng tập paper_id.")
    labels = split[config.SPLIT_COLUMN]
    if labels.isna().any() or set(labels) != {config.TRAIN_LABEL, config.TEST_LABEL}:
        raise ValueError("Bảng phân tập phải có đúng hai nhãn train/test và không thiếu.")

    merged = papers.merge(split, on=config.ID_COLUMN, validate="one_to_one")
    train = merged.loc[merged[config.SPLIT_COLUMN].eq(config.TRAIN_LABEL)].reset_index(drop=True)
    test = merged.loc[merged[config.SPLIT_COLUMN].eq(config.TEST_LABEL)].reset_index(drop=True)
    return train, test


def validate_predictions(
    predictions: pd.DataFrame,
    test_ids: Iterable,
    prediction_columns: Sequence[str],
) -> None:
    """Require one row per expected test ID and finite, nonnegative predictions."""
    expected = pd.Index(test_ids)
    ids = predictions[config.ID_COLUMN]
    if expected.hasnans or not expected.is_unique:
        raise ValueError("Danh sách paper_id test phải duy nhất và không thiếu.")
    if ids.isna().any() or not ids.is_unique or set(ids) != set(expected):
        raise ValueError("Dự đoán phải có đúng một dòng cho mỗi paper_id test.")
    if not prediction_columns:
        raise ValueError("Cần chỉ định ít nhất một cột dự đoán.")
    values = predictions[list(prediction_columns)].to_numpy(dtype=float)
    if not np.isfinite(values).all() or (values < 0).any():
        raise ValueError("Dự đoán phải hữu hạn, không thiếu và không âm.")
