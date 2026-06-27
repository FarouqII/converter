import subprocess
from pathlib import Path


def office_to_pdf(
    input_path: str,
    output_path: str
):

    input_file = Path(input_path)

    output_dir = Path(output_path).parent

    subprocess.run(
        [
            "soffice",
            "--headless",
            "--convert-to",
            "pdf",
            "--outdir",
            str(output_dir),
            str(input_file)
        ],
        check=True
    )