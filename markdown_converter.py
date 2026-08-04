
"""
Convert Gemini-generated text into LaTeX-safe plain text.

This reproduces the original simple pipeline:
TXT -> escape LaTeX characters -> LaTeX body
"""

from pathlib import Path

from markdown_cleaner import MarkdownCleaner


def latex_escape(text: str) -> str:
    """
    Escape LaTeX special characters safely in a single pass.

    Common Unicode symbols are converted to readable plain text,
    matching the behavior of the original notebook.
    """

    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
        "α": "alpha",
        "β": "beta",
        "γ": "gamma",
        "δ": "delta",
        "λ": "lambda",
        "μ": "mu",
        "σ": "sigma",
        "∀": "for all",
        "∈": "in",
        "⇓": "evaluates to",
        "→": "to",
        "←": "from",
        "≤": "<=",
        "≥": ">=",
        "≠": "!=",
        "×": "x",
        "–": "--",
        "—": "---",
        "“": "``",
        "”": "''",
        "’": "'",
    }

    # One-pass conversion prevents newly inserted LaTeX commands
    # from being escaped again.
    return "".join(replacements.get(char, char) for char in text)


class MarkdownConverter:

    def __init__(self):
        self.cleaner = MarkdownCleaner()

    def convert_to_string(
        self,
        input_txt,
    ):
        input_txt = Path(input_txt)

        text = input_txt.read_text(
            encoding="utf-8"
        )

        text = self.cleaner.clean(text)

        return self.markdown_to_latex(text)

    def convert(
        self,
        input_txt,
        output_tex,
    ):
        output_tex = Path(output_tex)

        latex = self.convert_to_string(
            input_txt
        )

        output_tex.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        output_tex.write_text(
            latex,
            encoding="utf-8"
        )

        print("Saved:", output_tex)

        return latex

    def markdown_to_latex(
        self,
        markdown,
    ):
        # Preserve the original notebook behavior:
        # render the generated paper as LaTeX-safe plain text.
        return latex_escape(markdown)
