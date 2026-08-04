
from pathlib import Path

# =====================================================
# PROJECT
# =====================================================

import os

# Repository root
PROJECT_ROOT = Path(__file__).resolve().parent

# =====================================================
# DATA
# =====================================================

PDF_ROOT = Path(
    os.getenv(
        "PDF_ROOT",
        ""
    )
)

# =====================================================
# DIRECTORIES
# =====================================================

PROMPT_DIR = PROJECT_ROOT / "prompts"

TEMPLATE_DIR = PROJECT_ROOT / "templates"

OUTPUT_ROOT = PROJECT_ROOT / "outputs"

LOG_DIR = PROJECT_ROOT / "logs"

# =====================================================
# CREATE DIRECTORIES
# =====================================================

for directory in [

    PROMPT_DIR,

    TEMPLATE_DIR,

    OUTPUT_ROOT,

    LOG_DIR,

]:

    directory.mkdir(
        parents=True,
        exist_ok=True
    )

# =====================================================
# GEMINI
# =====================================================

MODEL_NAME = "gemini-2.5-pro"

SUPPORTED_TARGETS = (
    8,
    6,
    4,
    2,
)

# =====================================================
# RETRY
# =====================================================

MAX_RETRIES = 5

RETRY_MIN_SECONDS = 5

RETRY_MAX_SECONDS = 60

# =====================================================
# PDF
# =====================================================

PDF_COMPILE_TIMEOUT = 180

# =====================================================
# DEFAULT FILENAMES
# =====================================================

STATUS_FILENAME = "run_status.csv"

METADATA_FILENAME = "metadata.json"
