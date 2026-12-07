"""Text normalization utilities for CMWhisper."""

import unicodedata


def normalize_basic(text: str) -> str:
    """Normalize Unicode, case, and whitespace."""
    text = unicodedata.normalize("NFC", text)
    text = text.lower()
    return " ".join(text.split())
