
"""
Entry point for batch paper compression.
"""

from google.colab import userdata

from config import (
    PDF_ROOT,
    OUTPUT_ROOT,
)

from batch_runner import BatchRunner

# =====================================================
# API KEY
# =====================================================

API_KEY = userdata.get("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError(
        "Cannot find GEMINI_API_KEY in Colab Secrets."
    )

# =====================================================
# USER SETTINGS
# =====================================================

TARGET_PAGES = 8

INPUT_DIR = PDF_ROOT

OUTPUT_DIR = (
    OUTPUT_ROOT /
    f"{TARGET_PAGES}page"
)

STATUS_CSV = (
    OUTPUT_DIR /
    "run_status.csv"
)

# =====================================================
# RUN
# =====================================================

runner = BatchRunner(
    api_key=API_KEY
)

results = runner.run(

    pdf_dir=INPUT_DIR,

    output_root=OUTPUT_DIR,

    target_pages=TARGET_PAGES,

    status_csv=STATUS_CSV,

)

print()

print("=" * 80)
print("Finished")
print("=" * 80)

print(results["status"].value_counts())

print()

print("Output:")
print(OUTPUT_DIR)

print()

print("Status:")
print(STATUS_CSV)
