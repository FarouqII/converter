import fitz
from pathlib import Path
from pypdf import PdfReader
from pypdf import PdfWriter
import zipfile
import subprocess
from pypdf import PdfWriter

def pdf_to_png(
    input_path: str,
    output_path: str
):

    pdf = fitz.open(input_path)

    page = pdf[0]

    pix = page.get_pixmap()

    pix.save(output_path)

    pdf.close()


def pdf_to_jpg(
    input_path: str,
    output_path: str
):

    pdf = fitz.open(input_path)

    page = pdf[0]

    pix = page.get_pixmap()

    temp_png = (
        Path(output_path)
        .with_suffix(".png")
    )

    pix.save(str(temp_png))

    from PIL import Image

    Image.open(
        temp_png
    ).convert("RGB").save(
        output_path,
        "JPEG"
    )

    temp_png.unlink(
        missing_ok=True
    )

    pdf.close()

def merge_pdfs(
    input_paths: list[str],
    output_path: str
):

    writer = PdfWriter()

    for pdf_path in input_paths:
        writer.append(pdf_path)

    with open(output_path, "wb") as f:
        writer.write(f)

def split_pdf(
    input_path: str,
    output_dir: str
):

    reader = PdfReader(input_path)

    created_files = []

    for page_number, page in enumerate(reader.pages):

        writer = PdfWriter()

        writer.add_page(page)

        output_file = (
            Path(output_dir)
            / f"page_{page_number + 1}.pdf"
        )

        with open(output_file, "wb") as f:
            writer.write(f)

        created_files.append(
            str(output_file)
        )

    return created_files

def extract_pages(
    input_path: str,
    pages: list[int],
    output_path: str
):

    reader = PdfReader(input_path)

    writer = PdfWriter()

    for page_number in pages:
        writer.add_page(
            reader.pages[page_number]
        )

    with open(output_path, "wb") as f:
        writer.write(f)
    
def pdf_to_png_zip(
    input_path: str,
    output_zip: str
):

    pdf = fitz.open(input_path)

    temp_dir = (
        Path(output_zip)
        .parent
        / "temp_pages"
    )

    temp_dir.mkdir(
        exist_ok=True
    )

    generated_files = []

    for page_index in range(len(pdf)):

        page = pdf[page_index]

        pix = page.get_pixmap()

        image_file = (
            temp_dir
            / f"page_{page_index+1}.png"
        )

        pix.save(str(image_file))

        generated_files.append(
            image_file
        )

    with zipfile.ZipFile(
        output_zip,
        "w"
    ) as zipf:

        for file in generated_files:
            zipf.write(
                file,
                arcname=file.name
            )

    pdf.close()

def compress_pdf(
    input_path: str,
    output_path: str
):

    subprocess.run([
        "gs",
        "-sDEVICE=pdfwrite",
        "-dCompatibilityLevel=1.4",
        "-dPDFSETTINGS=/ebook",
        "-dNOPAUSE",
        "-dQUIET",
        "-dBATCH",
        f"-sOutputFile={output_path}",
        input_path
    ])

def merge_pdfs(
    input_paths: list[str],
    output_path: str
):

    writer = PdfWriter()

    for pdf_path in input_paths:
        writer.append(pdf_path)

    with open(output_path, "wb") as f:
        writer.write(f)