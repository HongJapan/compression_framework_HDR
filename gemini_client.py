
"""
Gemini Client

Responsible ONLY for communicating with Gemini.

No file saving.
No rendering.
No LaTeX.
"""

import time

from google import genai

from config import (
    MODEL_NAME,
    MAX_RETRIES,
    RETRY_MIN_SECONDS,
    RETRY_MAX_SECONDS,
)


class GeminiClient:

    def __init__(self, api_key):

        self.client = genai.Client(
            api_key=api_key
        )

    # ----------------------------------------------------
    # Upload
    # ----------------------------------------------------

    def upload_pdf(self, pdf_path):

        uploaded_file = self.client.files.upload(
            file=pdf_path
        )

        return uploaded_file

    # ----------------------------------------------------
    # Generate
    # ----------------------------------------------------

    def generate(
        self,
        uploaded_file,
        prompt
    ):

        last_error = None

        for attempt in range(MAX_RETRIES):

            try:

                response = self.client.models.generate_content(

                    model=MODEL_NAME,

                    contents=[
                        uploaded_file,
                        prompt
                    ]
                )

                return response.text

            except Exception as e:

                last_error = e

                wait_time = min(
                    RETRY_MIN_SECONDS * (2 ** attempt),
                    RETRY_MAX_SECONDS
                )

                print(
                    f"[Retry {attempt+1}/{MAX_RETRIES}] {e}"
                )

                time.sleep(wait_time)

        raise RuntimeError(last_error)

    # ----------------------------------------------------
    # Convenience wrapper
    # ----------------------------------------------------

    def compress_pdf(
        self,
        pdf_path,
        prompt
    ):

        uploaded = self.upload_pdf(
            pdf_path
        )

        return self.generate(
            uploaded,
            prompt
        )
