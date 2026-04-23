from pydantic import BaseModel, Field


class Transaction(BaseModel):
    date: str | None = Field(default=None, description="Transaction date from CSV")
    description: str = Field(..., description="Transaction description or merchant name")
    amount: float = Field(..., description="Transaction amount")
    category: str = Field(..., description="Predicted spending category")


class AnalyzeResponse(BaseModel):
    transactions: list[Transaction]
    summary: dict[str, float]

