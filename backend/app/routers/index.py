from typing import List
from fastapi import APIRouter, File, UploadFile, HTTPException
from app.services.index_service import IndexService

router = APIRouter()

@router.post("/")
def index_documents(files: List[UploadFile] = File(...)):
    total_chunks = 0
    for file in files:
        total_chunks += IndexService.process_pdf(file)
    return {"status": "success", "chunks": total_chunks}
