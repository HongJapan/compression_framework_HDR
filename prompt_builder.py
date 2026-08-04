
from pathlib import Path

from config import PROMPT_DIR


def load_common_prompt():

    return (
        PROMPT_DIR
        / "common_prompt.txt"
    ).read_text(
        encoding="utf-8"
    )


def load_page_prompt(
    target_pages: int
):

    file = (
        PROMPT_DIR
        / f"{target_pages}page.txt"
    )

    return file.read_text(
        encoding="utf-8"
    )


def build_prompt(
    paper_placeholder="{paper}"
):

    raise NotImplementedError(
        "Use build_prompt_for_pages()."
    )


def build_prompt_for_pages(
    target_pages: int,
    paper_text: str
):

    common = load_common_prompt()

    page = load_page_prompt(
        target_pages
    )

    prompt = (
        common
        + "\n\n"
        + page
    )

    prompt = prompt.replace(
        "{paper}",
        paper_text
    )

    return prompt
