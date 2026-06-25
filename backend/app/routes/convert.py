from pathlib import Path

from fastapi import APIRouter
from fastapi import UploadFile
from fastapi.responses import (FileResponse)

import shutil

from app.services.image_converter import (
    png_to_webp
)

from app.models.conversion_request import (
    ConversionRequest
)

from app.services.converter_registry import (
    registry
)

router = APIRouter()

BASE_DIR = Path(__file__).resolve().parents[3]

UPLOAD_DIR = (
    BASE_DIR /
    "storage" /
    "uploads"
)

OUTPUT_DIR = (
    BASE_DIR /
    "storage" /
    "outputs"
)

UPLOAD_DIR.mkdir(
    parents=True,
    exist_ok=True
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)

@router.post("/upload")
async def upload_file(file: UploadFile):

    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    return {
        "success": True,
        "filename": file.filename
    }

@router.post("/convert")
async def convert_file(
    request: ConversionRequest
):

    converter = registry.get(
        (
            request.source_format.lower(),
            request.target_format.lower()
        )
    )

    if converter is None:
        return {
            "error":
            "conversion not supported"
        }

    input_path = (
        UPLOAD_DIR /
        request.filename
    )

    output_filename = (
        f"{input_path.stem}"
        f".{request.target_format}"
    )

    output_path = (
        OUTPUT_DIR /
        output_filename
    )

    if not input_path.exists():
        return {
            "error":
            f"{request.filename} not found"
        }

    converter(
        str(input_path),
        str(output_path)
    )

    return {
        "success": True,
        "output_file":
        output_filename
    }

@router.get("/download/{filename}")
def download_file(filename: str):
    file_path = (OUTPUT_DIR / filename)

    return FileResponse(path=file_path, filename=filename)