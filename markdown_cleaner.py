
"""
Utilities for cleaning Gemini-generated markdown
before converting to LaTeX.
"""

import re


class MarkdownCleaner:

    def __init__(self):
        pass

    def clean(self, text: str):

        text = self.normalize_newlines(text)

        text = self.remove_trailing_spaces(text)

        text = self.collapse_blank_lines(text)

        text = self.normalize_headings(text)

        return text

    # ----------------------------------------------

    def normalize_newlines(self, text):

        text = text.replace("\r\n", "\n")

        text = text.replace("\r", "\n")

        return text

    # ----------------------------------------------

    def remove_trailing_spaces(self, text):

        lines = []

        for line in text.split("\n"):

            lines.append(line.rstrip())

        return "\n".join(lines)

    # ----------------------------------------------

    def collapse_blank_lines(self, text):

        return re.sub(
            r"\n{3,}",
            "\n\n",
            text
        )

    # ----------------------------------------------

    def normalize_headings(self, text):

        lines = []

        for line in text.split("\n"):

            line = line.strip()

            if line.startswith("#"):

                hashes = len(line) - len(line.lstrip("#"))

                title = line.lstrip("#").strip()

                hashes = min(hashes, 3)

                line = "#" * hashes + " " + title

            lines.append(line)

        return "\n".join(lines)
