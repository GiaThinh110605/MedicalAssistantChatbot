from fastapi import APIRouter, UploadFile, File
from modules.load_vectorstore import load_vectorstore
from typing import List
from fastapi.responses import JSONResponse
from logger import logger

router = APIRouter()

@router.post("/upload-pdfs/")
async def upload_pdfs(files: List[UploadFile] = File(...)):
    try:
        logger.info("Received uploaded files")
        load_vectorstore(files)
        logger.info("Document added to vectorstore")
        return {"messages": "Files processed and vectorestore updated"} 
    except Exception as e:
        logger.exception("Error during PDF upload")
        return JSONResponse(status_code=500, content={"error": str(e)})