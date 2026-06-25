from app.services.image_converter import *

registry = {
    ("png", "webp"): png_to_webp,
    ("png", "jpg"): png_to_jpg,

    ("jpg", "png"): jpg_to_png,
    ("jpg", "webp"): jpg_to_webp,

    ("webp", "png"): webp_to_png,
    ("webp", "jpg"): webp_to_jpg,
}