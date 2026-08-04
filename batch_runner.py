
"""
Batch paper compression pipeline.

PDF
 ↓
Gemini
 ↓
txt
 ↓
tex
 ↓
pdf
"""

import time
import pandas as pd

from pathlib import Path

from compressor import PaperCompressor
from document_renderer import DocumentRenderer


class BatchRunner:

    def __init__(self, api_key):

        self.compressor = PaperCompressor(api_key)

        self.renderer = DocumentRenderer()

    # --------------------------------------------------

    def run(
        self,
        pdf_dir,
        output_root,
        target_pages,
        status_csv,
    ):

        pdf_dir = Path(pdf_dir)
        output_root = Path(output_root)
        status_csv = Path(status_csv)

        output_root.mkdir(
            parents=True,
            exist_ok=True
        )

        results = []

        pdf_files = sorted(
            pdf_dir.glob("*.pdf")
        )

        N = len(pdf_files)

        for idx, pdf in enumerate(pdf_files, start=1):

            print("=" * 80)
            print(f"[{idx}/{N}] {pdf.name}")

            paper_id = pdf.stem

            paper_dir = output_root / paper_id

            txt_path = paper_dir / f"{paper_id}.txt"

            tex_path = paper_dir / f"{paper_id}.tex"

            pdf_path = paper_dir / f"{paper_id}.pdf"

            if pdf_path.exists():

                print("✓ Skip")

                results.append({
                    "paper": paper_id,
                    "status": "skip"
                })

                pd.DataFrame(results).to_csv(
                    status_csv,
                    index=False
                )

                continue

            start = time.time()

            try:

                self.compressor.compress(
                    pdf,
                    target_pages,
                    txt_path,
                )

                render_result = self.renderer.render(
                    txt_path,
                    paper_dir,
                )

                elapsed = round(
                    time.time() - start,
                    2
                )

                results.append({

                    "paper": paper_id,

                    "status": "success" if render_result["success"] else "tex_only",

                    "elapsed": elapsed

                })

            except Exception as e:

                results.append({

                    "paper": paper_id,

                    "status": "failed",

                    "error": str(e)

                })

                print(e)

            pd.DataFrame(results).to_csv(
                status_csv,
                index=False
            )

        return pd.DataFrame(results)
