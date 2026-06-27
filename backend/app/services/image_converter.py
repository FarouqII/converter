from PIL import Image
import pillow_avif

def png_to_webp(input_path, output_path):
    Image.open(input_path).save(
        output_path,
        "WEBP"
    )


def png_to_jpg(input_path, output_path):
    Image.open(input_path).convert("RGB").save(
        output_path,
        "JPEG"
    )


def jpg_to_png(input_path, output_path):
    Image.open(input_path).save(
        output_path,
        "PNG"
    )


def jpg_to_webp(input_path, output_path):
    Image.open(input_path).save(
        output_path,
        "WEBP"
    )


def webp_to_png(input_path, output_path):
    Image.open(input_path).save(
        output_path,
        "PNG"
    )


def webp_to_jpg(input_path, output_path):
    Image.open(input_path).convert("RGB").save(
        output_path,
        "JPEG"
    )

def avif_to_png(input_path, output_path):
    Image.open(input_path).save(
        output_path,
        "PNG"
    )


def avif_to_jpg(input_path, output_path):
    Image.open(input_path).convert("RGB").save(
        output_path,
        "JPEG"
    )


def png_to_avif(input_path, output_path):
    Image.open(input_path).save(
        output_path,
        "AVIF"
    )


def jpg_to_avif(input_path, output_path):
    Image.open(input_path).save(
        output_path,
        "AVIF"
    )