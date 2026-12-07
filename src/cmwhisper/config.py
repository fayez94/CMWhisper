"""Central configuration for CMWhisper."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ModelConfig:
    model_id: str = "fayez94/whisper-medium_codeMixed_ASR"
    sample_rate: int = 16000
    revision: str | None = None


DEFAULT_CONFIG = ModelConfig()
