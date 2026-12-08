"""Whisper model loading and inference for CMWhisper."""

from pathlib import Path

import torch
from transformers import (
    WhisperForConditionalGeneration,
    WhisperProcessor,
)

from cmwhisper.config import DEFAULT_CONFIG, ModelConfig
from cmwhisper.normalization import normalize_text_v2
from cmwhisper.preprocessing import load_audio


class ASREngine:
    """Reusable speech recognition engine."""

    def __init__(self, config: ModelConfig = DEFAULT_CONFIG):
        self.config = config

        # Use CUDA when available; otherwise use CPU for stability.
        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        self.dtype = torch.float16 if self.device == "cuda" else torch.float32

        self.processor = WhisperProcessor.from_pretrained(
            config.model_id,
            revision=config.revision,
        )

        self.model = WhisperForConditionalGeneration.from_pretrained(
            config.model_id,
            revision=config.revision,
            torch_dtype=self.dtype,
        ).to(self.device)

        self.model.eval()

    @torch.inference_mode()
    def transcribe(self, audio_path: str | Path, normalize: bool = False) -> str:
        """Convert an audio file into text."""
        audio = load_audio(
            audio_path,
            self.config.sample_rate,
        )

        inputs = self.processor(
            audio,
            sampling_rate=self.config.sample_rate,
            return_tensors="pt",
            return_attention_mask=True,
        )

        predicted_ids = self.model.generate(
            inputs.input_features.to(self.device, dtype=self.dtype),
            attention_mask=inputs.attention_mask.to(self.device),
        )

        transcription = self.processor.batch_decode(
            predicted_ids,
            skip_special_tokens=True,
            clean_up_tokenization_spaces=False,
        )[0]

        if normalize:
            return normalize_text_v2(transcription)

        return transcription
