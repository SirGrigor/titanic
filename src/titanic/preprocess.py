"""Data loading and preprocessing."""

import pandas as pd

from titanic.config import DATA_RAW


def load_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Load train and test CSVs from data/raw/."""
    train = pd.read_csv(DATA_RAW / "train.csv")
    test = pd.read_csv(DATA_RAW / "test.csv")
    return train, test


def fill_missing(df: pd.DataFrame) -> pd.DataFrame:
    """Handle missing values."""
    df = df.copy()
    df["Age"] = df["Age"].fillna(df["Age"].median())
    df["Fare"] = df["Fare"].fillna(df["Fare"].median())
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
    return df
