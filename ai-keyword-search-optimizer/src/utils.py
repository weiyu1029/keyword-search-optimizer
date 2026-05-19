from pathlib import Path
from typing import Dict, List

import pandas as pd


def save_results(results: List[Dict], output_path: str) -> None:
    """
    Save keyword optimization results as a CSV file.
    """
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    df = pd.DataFrame(results)
    df.to_csv(output_file, index=False)


def convert_to_csv(df: pd.DataFrame) -> bytes:
    """
    Convert a dataframe to CSV bytes for Streamlit download.
    """
    return df.to_csv(index=False).encode("utf-8")
