"""Audio preprocessing utilities for CMWhisper."""

from pathlib import Path

import librosa
import numpy as np

from cmwhisper.config import DEFAULT_CONFIG


def load_audio(
    audio_path: str | Path,
    sample_rate: int = DEFAULT_CONFIG.sample_rate,
) -> np.ndarray:
    """Load audio as a mono waveform at the target sampling rate."""
    path = Path(audio_path)

    if not path.is_file():
        raise FileNotFoundError(f"Audio file not found: {path}")

    audio, _ = librosa.load(
        path,
        sr=sample_rate,
        mono=True,
        dtype=np.float32,
    )

    if audio.size == 0 or not np.isfinite(audio).all():
        raise ValueError("Audio is empty or contains invalid values.")

    return audio
