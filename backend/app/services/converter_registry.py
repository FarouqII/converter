from app.services.image_converter import *
from app.services.office_converter import (
    office_to_pdf
)
from app.services.pdf_converter import (
    pdf_to_png,
    pdf_to_jpg
)

registry = {
    ("png", "webp"): png_to_webp,
    ("png", "jpg"): png_to_jpg,
    ("png", "avif"): png_to_avif,

    ("jpg", "png"): jpg_to_png,
    ("jpg", "webp"): jpg_to_webp,
    ("jpg", "avif"): jpg_to_avif,

    ("webp", "png"): webp_to_png,
    ("webp", "jpg"): webp_to_jpg,

    ("avif", "png"): avif_to_png,
    ("avif", "jpg"): avif_to_jpg,

    ("pdf", "png"): pdf_to_png,
    ("pdf", "jpg"): pdf_to_jpg,

    ("docx", "pdf"): office_to_pdf,

    ("pptx", "pdf"): office_to_pdf,

    ("xlsx", "pdf"): office_to_pdf,
}
