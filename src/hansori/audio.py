from __future__ import annotations

import hashlib
import wave
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class WaveInfo:
    """Small amount of metadata needed for dataset audits."""

    path: Path
    sample_rate: int
    channels: int
    frames: int
    sample_width: int

    @property
    def duration(self) -> float:
        return self.frames / self.sample_rate if self.sample_rate else 0.0


def read_wave_info(path: str | Path) -> WaveInfo:
    """Read metadata from a PCM WAV file without loading samples."""
    wave_path = Path(path)
    with wave.open(str(wave_path), "rb") as handle:
        return WaveInfo(
            wave_path,
            handle.getframerate(),
            handle.getnchannels(),
            handle.getnframes(),
            handle.getsampwidth(),
        )


def sha256_file(path: str | Path, *, chunk_size: int = 1024 * 1024) -> str:
    """Return the SHA-256 digest for a file."""
    digest = hashlib.sha256()
    with Path(path).open("rb") as handle:
        while chunk := handle.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def validate_sample_rate(rate: int, *, expected: int = 16000) -> bool:
    """Return true when a sample rate matches the expected ASR rate."""
    return rate == expected
