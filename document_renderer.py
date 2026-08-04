
"""
Convert a compressed TXT file into TEX and PDF.
"""

import shutil
import subprocess
from pathlib import Path

from markdown_converter import MarkdownConverter
from config import TEMPLATE_DIR, PDF_COMPILE_TIMEOUT


class DocumentRenderer:

    def __init__(self):
        self.converter = MarkdownConverter()

        self.template = (
            TEMPLATE_DIR / "article_template.tex"
        ).read_text(
            encoding="utf-8"
        )

    def render(
        self,
        input_txt,
        output_dir,
    ):
        input_txt = Path(input_txt)
        output_dir = Path(output_dir)

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        tex_path = output_dir / f"{input_txt.stem}.tex"
        pdf_path = output_dir / f"{input_txt.stem}.pdf"

        latex_body = self.converter.convert_to_string(
            input_txt
        )

        latex_document = self.template.replace(
            "{content}",
            latex_body
        )

        tex_path.write_text(
            latex_document,
            encoding="utf-8"
        )

        success = self.compile_pdf(
            tex_path=tex_path,
            output_dir=output_dir,
            pdf_path=pdf_path,
        )

        return {
            "success": success,
            "tex_path": tex_path,
            "pdf_path": pdf_path,
        }

    def compile_pdf(
        self,
        tex_path,
        output_dir,
        pdf_path,
    ):
        if shutil.which("pdflatex") is None:
            print("pdflatex is not installed.")
            return False

        try:
            result = subprocess.run(
                [
                    "pdflatex",
                    "-interaction=nonstopmode",
                    "-output-directory",
                    str(output_dir),
                    str(tex_path),
                ],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                timeout=PDF_COMPILE_TIMEOUT,
            )

        except subprocess.TimeoutExpired:
            print("PDF compilation timed out.")
            return False

        # A PDF may still be produced despite non-fatal LaTeX errors.
        if pdf_path.exists() and pdf_path.stat().st_size > 0:
            print(
                f"PDF compiled: {pdf_path} "
                f"({pdf_path.stat().st_size} bytes)"
            )
            return True

        print(result.stdout[-4000:])
        print(result.stderr[-2000:])
        print("PDF compilation failed.")

        return False
