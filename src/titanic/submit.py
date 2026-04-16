"""Generate and submit predictions to Kaggle."""

from datetime import datetime

import pandas as pd

from titanic.config import SUBMISSIONS_DIR


def create_submission(test_ids: pd.Series, predictions, tag: str = "") -> str:
    """Create a submission CSV and return its path."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    suffix = f"_{tag}" if tag else ""
    filename = f"submission_{timestamp}{suffix}.csv"
    path = SUBMISSIONS_DIR / filename

    sub = pd.DataFrame({"PassengerId": test_ids, "Survived": predictions})
    sub.to_csv(path, index=False)
    print(f"Submission saved: {path}")
    return str(path)


def submit_to_kaggle(filepath: str, message: str = ""):
    """Submit a CSV to the Titanic competition via Kaggle CLI."""
    import subprocess

    cmd = [
        "kaggle", "competitions", "submit",
        "-c", "titanic",
        "-f", filepath,
        "-m", message or "Automated submission",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    if result.returncode != 0:
        print(f"Error: {result.stderr}")
