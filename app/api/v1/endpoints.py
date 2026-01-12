from typing import List
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.schemas.extraction import ExtractionResponse
from app.services.file_processing import process_upload
from app.services.llm_service import extract_document_data

router = APIRouter()

@router.post("/extract", response_model=List[ExtractionResponse])
async def extract_documents(files: List[UploadFile] = File(...)):
    results = []
    
    for file in files:
        try:
            # 1. Process file (convert to images)
            images = await process_upload(file)
            
            # 2. Extract data using LLM
            data = await extract_document_data(images)
            
            # 3. Append result
            results.append(ExtractionResponse(
                filename=file.filename,
                data=data
            ))
        except Exception as e:
            # Handle individual file errors without failing the whole batch
            # We treat it as an extraction error or generic error
            # But here we just log and maybe return a failing status for that file?
            # Better to return an error object in the data.
            # (In a real app, we'd have error logging)
            from app.schemas.extraction import UnknownDocument
            results.append(ExtractionResponse(
                filename=file.filename,
                data=UnknownDocument(document_type="unknown", error=str(e))
            ))
            
    return results
