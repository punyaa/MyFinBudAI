from io import BytesIO

import pandas as pd
from fastapi import UploadFile


def read_csv_from_path(file_path: str) -> pd.DataFrame:
    """Load transaction data from a CSV file path."""
    return pd.read_csv(file_path)


def read_csv_from_upload(file: UploadFile, file_content: bytes) -> pd.DataFrame:
    """Load transaction data from an uploaded CSV file."""
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise ValueError(f"Uploaded file must be a CSV, received: {file.filename!r}")
    return pd.read_csv(BytesIO(file_content))
