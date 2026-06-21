from fastapi import APIRouter, UploadFile, File, Form
import shutil
import os

from app.services.pdf_services import load_and_split_pdf
from app.services.vector_store_services import create_vectorstore
from app.services.pdf_security_service import PDFSecurityService

router = APIRouter()

os.makedirs("uploads", exist_ok=True)

# @router.post("/upload-pdf", response_model=dict)
from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form
)

@router.post("/upload-pdf")
async def upload_pdf(
    file: UploadFile = File(...),
    password: str | None = Form(None)
):

    try:

        filepath = f"uploads/{file.filename}"

        # Save file first
        with open(filepath, "wb") as f:

            shutil.copyfileobj(file.file, f)

        print("PDF SAVED")

        # encrypted?
        if PDFSecurityService.is_pdf_encrypted(
            filepath
        ):

            # no password supplied
            if not password:

                return {

                    "status": "102",

                    "message":
                    "PDF password required"
                }

            # decrypt
            try:
                filepath = (
                    PDFSecurityService.decrypt_pdf(
                        filepath,
                        password
                    )
                )

            except Exception:

                return {
                    "status": "103",
                    "message": "Invalid PDF Password"
                }

        chunks = load_and_split_pdf(
            filepath
        )

        create_vectorstore(
            chunks,
            file.filename
        )

        return {

            "status": "100",

            "message":
            "PDF Uploaded Successfully"
        }

    except Exception as e:

        if (
            "Invalid PDF password"
            in str(e)
         ):
            return {
                "status": "103",
                "message":
                "Invalid PDF password"
            }

        return {
            "status": "101",
            "message": f"PDF Upload Failed,{str(e)}",
            "error": str(e)
        }