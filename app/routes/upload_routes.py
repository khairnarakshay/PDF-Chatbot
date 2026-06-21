from fastapi import APIRouter, UploadFile, File
import shutil
import os

from app.services.pdf_services import load_and_split_pdf
from app.services.vector_store_services import create_vectorstore

router = APIRouter()

os.makedirs("uploads", exist_ok=True)

@router.post("/upload-pdf", response_model=dict)
async def upload_pdf(file: UploadFile = File(...)):

    try:

        filepath = f"uploads/{file.filename}"

        # Save file first
        with open(filepath, "wb") as f:

            shutil.copyfileobj(file.file, f)

        print("PDF SAVED")

        # Process PDF
        chunks = load_and_split_pdf(filepath)

        print("CHUNKS CREATED:", len(chunks))

        # Create vector DB
        collection_name = file.filename
        create_vectorstore(chunks, collection_name)

        print("VECTOR DB CREATED")

        return {
            "status": "100",
            "message": "PDF Uploaded Successfully"
        }

    except Exception as e:

        print("ERROR:", e)

        return {
            "status": "101",
            "message": "PDF Upload Failed",
            "error": str(e)
        }