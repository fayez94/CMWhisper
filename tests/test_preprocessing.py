import numpy as np
import soundfile as sf
import pytest

from cmwhisper.preprocessing import load_audio


def test_load_audio(tmp_path):
    audio_path = tmp_path / "test.wav"
    stereo_audio = np.zeros((44100, 2), dtype=np.float32)

    sf.write(audio_path, stereo_audio, 44100)

    audio = load_audio(audio_path)

    assert audio.shape == (16000,)
    assert audio.dtype == np.float32


def test_missing_audio_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_audio(tmp_path / "missing.wav")
