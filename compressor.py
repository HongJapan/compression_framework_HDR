
"""
High-level paper compressor.

Workflow

PDF
 ↓
Prompt Builder
 ↓
Gemini
 ↓
Save txt
"""

from pathlib import Path

from prompt_builder import build_prompt_for_pages
from gemini_client import GeminiClient


class PaperCompressor:

    def __init__(self, api_key):

        self.client = GeminiClient(api_key)

    def compress(
        self,
        pdf_path,
        target_pages,
        output_txt,
    ):

        pdf_path = Path(pdf_path)
        output_txt = Path(output_txt)

        print(f"Compressing {pdf_path.name} -> {target_pages} pages")

        prompt = build_prompt_for_pages(
            target_pages,
            paper_text="{paper}"
        )

        compressed = self.client.compress_pdf(
            pdf_path,
            prompt,
        )

        output_txt.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        output_txt.write_text(
            compressed,
            encoding="utf-8"
        )

        print("Saved:", output_txt)

        return compressed
