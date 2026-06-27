from pathlib import Path

from typing import List, Annotated
from fastapi import Form, APIRouter, File, UploadFile
from fastapi.responses import (FileResponse)
import zipfile
from pydantic import WithJsonSchema

from typing import List
from app.services.pdf_converter import (
    merge_pdfs
)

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

@router.post("/convert-file")
async def convert_uploaded(
    file: UploadFile,
    target_format: str = Form(...)
):
    source_format = (
        Path(file.filename)
        .suffix
        .replace(".", "")
        .lower()
    )

    input_path = (
        UPLOAD_DIR / file.filename
    )

    with open(input_path, "wb") as buffer:
        shutil.copyfileobj(
            file.file,
            buffer
        )

    print("Source:", source_format)
    print("Target:", target_format.lower())
    print("Registry Keys:", registry.keys())
    
    converter = registry.get(
        (
            source_format,
            target_format.lower()
        )
    )

    if converter is None:
        return {
            "error":
            f"{source_format} -> "
            f"{target_format} not supported"
        }
    
    output_filename = (
        f"{input_path.stem}"
        f".{target_format}"
    )

    output_path = (
        OUTPUT_DIR / output_filename
    )

    converter(
        str(input_path),
        str(output_path)
    )

    return {
        "success": True,
        "download_url": f"/download/{output_filename}"
    }

SwaggerFile = Annotated[UploadFile, WithJsonSchema({"type": "string", "format": "binary"})]

@router.post("/batch-convert")
async def batch_convert(
    files: Annotated[list[SwaggerFile], File(...)],
    target_format: str = Form(...)
):

    saved_files = []

    for file in files:

        input_path = (
            UPLOAD_DIR /
            file.filename
        )

        with open(
            input_path,
            "wb"
        ) as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        saved_files.append(
            input_path
        )

    converted_files = []

    for input_path in saved_files:

        source_format = (
            input_path.suffix
            .replace(".", "")
            .lower()
        )

        converter = registry.get(
            (
                source_format,
                target_format.lower()
            )
        )

        if not converter:
            continue

        output_path = (
            OUTPUT_DIR /
            f"{input_path.stem}"
            f".{target_format}"
        )

        converter(
            str(input_path),
            str(output_path)
        )

        converted_files.append(
            output_path
        )

    zip_name = "converted.zip"

    zip_path = (
        OUTPUT_DIR /
        zip_name
    )

    with zipfile.ZipFile(
        zip_path,
        "w"
    ) as zipf:

        for file in converted_files:

            zipf.write(
                file,
                arcname=file.name
            )

    return {
        "success": True,
        "download_url":
        f"/download/{zip_name}"
    }   

@router.post("/merge-pdfs")
async def merge_pdf_files(
    files: Annotated[list[SwaggerFile], File(...)]
):

    saved_files = []

    for file in files:

        file_path = (
            UPLOAD_DIR /
            file.filename
        )

        with open(
            file_path,
            "wb"
        ) as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        saved_files.append(
            str(file_path)
        )

    output_filename = (
        "merged.pdf"
    )

    output_path = (
        OUTPUT_DIR /
        output_filename
    )

    merge_pdfs(
        saved_files,
        str(output_path)
    )

    return {
        "success": True,
        "download_url":
        f"/download/{output_filename}"
    }

@router.get("/download/{filename}")
def download_file(filename: str):
    file_path = (OUTPUT_DIR / filename)

    return FileResponse(path=file_path, filename=filename)