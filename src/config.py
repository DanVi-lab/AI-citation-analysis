"""Shared paths, column names, and split settings for the DS111 project."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Input data, processed data, and snapshot documentation.
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
RAW_DATA_PATH = RAW_DATA_DIR / "openalex_ai_papers.csv"
CLEAN_DATA_PATH = PROCESSED_DATA_DIR / "openalex_ai_papers_clean.csv"
SPLIT_ASSIGNMENTS_PATH = PROCESSED_DATA_DIR / "split_assignments.csv"
DATA_DICTIONARY_PATH = DATA_DIR / "data_dictionary.md"
DATA_SNAPSHOT_PATH = DATA_DIR / "data_snapshot.md"

# Notebook outputs and files exchanged between modeling and reporting.
OUTPUTS_DIR = PROJECT_ROOT / "outputs"
TABLES_DIR = OUTPUTS_DIR / "tables"
FIGURES_DIR = OUTPUTS_DIR / "figures"
PREDICTIONS_DIR = OUTPUTS_DIR / "predictions"
S4_TEST_PREDICTIONS_PATH = PREDICTIONS_DIR / "s4_test_predictions.csv"
S5_TEST_PREDICTIONS_PATH = PREDICTIONS_DIR / "s5_test_predictions.csv"
S4_IRR_PATH = TABLES_DIR / "s4_irr.csv"
MODEL_METRICS_PATH = TABLES_DIR / "model_metrics.csv"
ERROR_BY_GROUP_PATH = TABLES_DIR / "error_by_group.csv"
PERMUTATION_IMPORTANCE_PATH = TABLES_DIR / "permutation_importance.csv"

# Common columns used when joining datasets and evaluating models.
ID_COLUMN = "paper_id"
TARGET_COLUMN = "cited_by_count"
YEAR_COLUMN = "publication_year"
SPLIT_COLUMN = "split"
TRAIN_LABEL = "train"
TEST_LABEL = "test"

NEGATIVE_BINOMIAL_PREDICTION_COLUMN = "pred_negative_binomial"
BASELINE_PREDICTION_COLUMN = "pred_baseline"
RANDOM_FOREST_PREDICTION_COLUMN = "pred_random_forest"

# Notebook 01 creates the stratified split. S4 and S5 reuse the saved CSV.
RANDOM_STATE = 42
TEST_SIZE = 0.20
STRATIFY_COLUMN = YEAR_COLUMN
