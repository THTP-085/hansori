import wave
from pathlib import Path

from hansori.audio import read_wave_info, validate_sample_rate


def test_read_wave_info(tmp_path: Path):
    path = tmp_path / "a.wav"
    with wave.open(str(path), "wb") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(16000)
        handle.writeframes(b"\0\0" * 160)
    info = read_wave_info(path)
    assert info.sample_rate == 16000
    assert validate_sample_rate(info.sample_rate)
