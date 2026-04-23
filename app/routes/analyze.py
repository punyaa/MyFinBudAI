from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.models.transaction import AnalyzeResponse
from app.services.transaction_service import analyze_transactions

router = APIRouter()


@router.post("/analyze", response_model=AnalyzeResponse)
async def analyze(file_path: str | None = Form(default=None), file: UploadFile | None = File(default=None)) -> AnalyzeResponse:
    """
    Analyze transactions from either:
    - a local CSV file path (file_path), or
    - an uploaded CSV file (file)
    """
    try:
        upload_content = await file.read() if file else None
        return analyze_transactions(file_path=file_path, upload=file, upload_content=upload_content)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

