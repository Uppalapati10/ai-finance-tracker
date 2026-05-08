from fastapi import APIRouter, UploadFile, File
from backend.services.pipeline import process_receipt

router = APIRouter()

@router.post("/upload-receipt/")
async def upload_receipt(file: UploadFile = File(...)):
    result = await process_receipt(file)
    return result