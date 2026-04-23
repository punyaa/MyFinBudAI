import pandas as pd
from fastapi import UploadFile

from app.models.transaction import AnalyzeResponse, Transaction
from app.utils.csv_utils import read_csv_from_path, read_csv_from_upload


def _categorize_description(description: str) -> str:
    """
    Placeholder categorizer for future NLP model integration.
    Later this can be replaced by DistilBERT, Gemini, or Ollama-based pipelines.
    """
    text = description.lower()
    if any(token in text for token in ("uber", "fuel", "gas", "metro", "bus", "train")):
        return "transport"
    if any(token in text for token in ("grocery", "supermarket", "mart")):
        return "groceries"
    if any(token in text for token in ("cafe", "restaurant", "food", "swiggy", "zomato")):
        return "food"
    if any(token in text for token in ("netflix", "spotify", "movie", "game")):
        return "entertainment"
    return "other"


def _clean_transactions(df: pd.DataFrame) -> pd.DataFrame:
    """Apply lightweight cleaning for MVP analysis."""
    frame = df.copy()
    frame.columns = [column.strip().lower() for column in frame.columns]

    if "description" not in frame.columns:
        raise ValueError("CSV must include a 'description' column.")
    if "amount" not in frame.columns:
        raise ValueError("CSV must include an 'amount' column.")

    frame["description"] = frame["description"].fillna("").astype(str).str.strip()
    frame = frame[frame["description"] != ""]

    frame["amount"] = pd.to_numeric(frame["amount"], errors="coerce").fillna(0.0)

    if "date" not in frame.columns:
        frame["date"] = None
    else:
        frame["date"] = frame["date"].astype(str)

    frame["category"] = frame["description"].apply(_categorize_description)
    return frame[["date", "description", "amount", "category"]]


def analyze_transactions(file_path: str | None = None, upload: UploadFile | None = None, upload_content: bytes | None = None) -> AnalyzeResponse:
    if not file_path and not upload:
        raise ValueError("Either file_path or upload must be provided.")

    if upload:
        if upload_content is None:
            raise ValueError("Uploaded file content is empty.")
        raw_df = read_csv_from_upload(upload, upload_content)
    else:
        raw_df = read_csv_from_path(file_path=file_path or "")

    cleaned_df = _clean_transactions(raw_df)
    summary = cleaned_df.groupby("category")["amount"].sum().round(2).to_dict()

    transactions = [
        Transaction(
            date=row["date"] if row["date"] not in ("", "nan", "None") else None,
            description=row["description"],
            amount=float(row["amount"]),
            category=row["category"],
        )
        for row in cleaned_df.to_dict("records")
    ]

    return AnalyzeResponse(transactions=transactions, summary=summary)
