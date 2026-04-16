"""Feature engineering for Titanic dataset."""

import pandas as pd


def extract_title(df: pd.DataFrame) -> pd.DataFrame:
    """Extract title from Name column."""
    df = df.copy()
    df["Title"] = df["Name"].str.extract(r" ([A-Za-z]+)\.", expand=False)
    # Group rare titles
    rare = df["Title"].value_counts()
    rare = rare[rare < 10].index
    df["Title"] = df["Title"].replace(rare, "Rare")
    return df


def add_family_features(df: pd.DataFrame) -> pd.DataFrame:
    """Create family-related features."""
    df = df.copy()
    df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
    df["IsAlone"] = (df["FamilySize"] == 1).astype(int)
    return df


def add_age_bin(df: pd.DataFrame) -> pd.DataFrame:
    """Bin Age into categories."""
    df = df.copy()
    df["AgeBin"] = pd.cut(df["Age"], bins=[0, 12, 18, 35, 60, 100],
                          labels=["Child", "Teen", "Young", "Middle", "Senior"])
    return df


def add_fare_bin(df: pd.DataFrame) -> pd.DataFrame:
    """Bin Fare into quartiles."""
    df = df.copy()
    df["FareBin"] = pd.qcut(df["Fare"], q=4, labels=["Low", "Mid", "High", "VeryHigh"])
    return df


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Apply all feature engineering steps."""
    df = extract_title(df)
    df = add_family_features(df)
    df = add_age_bin(df)
    df = add_fare_bin(df)
    return df
