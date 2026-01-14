from fastapi import APIRouter, UploadFile, File
from app.rag.ingest import ingest_document

router = APIRouter(tags=["Upload"])

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    content = await file.read()
    text = content.decode("utf-8")
    ingest_document(text)
    return {"status": "Document added successfully"}
