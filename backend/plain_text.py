import re


def to_plain_text(text: str) -> str:
    """Normalize response whitespace while preserving Markdown structure."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()