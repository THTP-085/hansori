from __future__ import annotations

from pathlib import Path

import yaml
from pydantic import BaseModel, Field


class PipelineSettings(BaseModel):
    """Configuration for a local speech dataset audit."""

    sample_rate: int = 16000
    language: str = "ko-KR"
    strict: bool = False
    max_caption_duration: float = Field(default=8.0, gt=0)


def load_settings(path: str | Path) -> PipelineSettings:
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}
    return PipelineSettings.model_validate(data)
