"""Text slugification helpers."""


def slugify(text: str) -> str:
    """Lowercase text, remove punctuation, and join words with hyphens."""
    without_punctuation = "".join(
        character for character in text.lower() if character.isalnum() or character.isspace()
    )
    return "-".join(without_punctuation.split())

# approved edit
