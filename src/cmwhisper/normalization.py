"""Text normalization utilities for CMWhisper."""

import unicodedata


def normalize_basic(text: str) -> str:
    """Normalize Unicode, case, and whitespace."""
    text = unicodedata.normalize("NFC", text)
    text = text.lower()
    return " ".join(text.split())


import re


def normalize_text_v2(text):
    """Apply experimental V2 text normalization."""
    text = unicodedata.normalize("NFC", str(text))
    text = text.casefold()
    text = re.sub(r"[-‐-‒–—―]", " ", text)
    text = "".join(
        char for char in text
        if not unicodedata.category(char).startswith("P")
    )
    return re.sub(r"\s+", " ", text).strip()
