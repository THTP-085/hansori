from dataclasses import dataclass


@dataclass(frozen=True)
class Transcript:
    """A transcript string with optional language metadata."""

    text: str
    language: str = "ko-KR"
    speaker: str | None = None
