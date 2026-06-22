from __future__ import annotations

import csv
from collections.abc import Iterable
from pathlib import Path

from pydantic import BaseModel, Field, field_validator

from .exceptions import ManifestError
from .locale import normalize_language_tag
from .text import normalize_transcript


class AudioRecord(BaseModel):
    """One audio/transcript item in a speech dataset manifest."""

    id: str
    audio_path: str
    transcript: str
    duration: float | None = Field(default=None, ge=0)
    sample_rate: int | None = Field(default=None, gt=0)
    language: str = "ko-KR"
    speaker: str | None = None
    split: str | None = None

    @field_validator("id", "audio_path")
    @classmethod
    def _not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("field must not be blank")
        return value.strip()

    @field_validator("language")
    @classmethod
    def _language(cls, value: str) -> str:
        return normalize_language_tag(value)

    def normalized_transcript(self) -> str:
        """Return a scoring-friendly normalized transcript."""
        return normalize_transcript(self.transcript)


class Manifest(BaseModel):
    """A collection of audio records with convenience IO helpers."""

    records: list[AudioRecord]

    @classmethod
    def from_jsonl(cls, path: str | Path) -> Manifest:
        records = []
        for line_no, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                records.append(AudioRecord.model_validate_json(line))
            except Exception as exc:
                raise ManifestError(f"invalid jsonl record at line {line_no}: {exc}") from exc
        manifest = cls(records=records)
        manifest.validate_unique_ids()
        return manifest

    @classmethod
    def from_csv(cls, path: str | Path) -> Manifest:
        with Path(path).open(newline="", encoding="utf-8") as handle:
            reader = csv.DictReader(handle)
            records = [AudioRecord.model_validate(_clean_csv_row(row)) for row in reader]
        manifest = cls(records=records)
        manifest.validate_unique_ids()
        return manifest

    def to_jsonl(self, path: str | Path) -> None:
        data = "\n".join(record.model_dump_json() for record in self.records) + "\n"
        Path(path).write_text(data, encoding="utf-8")

    def to_csv(self, path: str | Path) -> None:
        fields = [
            "id",
            "audio_path",
            "transcript",
            "duration",
            "sample_rate",
            "language",
            "speaker",
            "split",
        ]
        with Path(path).open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            for record in self.records:
                writer.writerow(record.model_dump())

    def validate_unique_ids(self) -> None:
        seen: set[str] = set()
        duplicates: set[str] = set()
        for record in self.records:
            if record.id in seen:
                duplicates.add(record.id)
            seen.add(record.id)
        if duplicates:
            raise ManifestError(f"duplicate record ids: {', '.join(sorted(duplicates))}")

    def total_duration(self) -> float:
        return sum(record.duration or 0.0 for record in self.records)

    def by_split(self) -> dict[str, list[AudioRecord]]:
        out: dict[str, list[AudioRecord]] = {}
        for record in self.records:
            out.setdefault(record.split or "unsplit", []).append(record)
        return out


def build_manifest(records: Iterable[AudioRecord]) -> Manifest:
    """Build a manifest and check duplicate ids."""
    manifest = Manifest(records=list(records))
    manifest.validate_unique_ids()
    return manifest


def _clean_csv_row(row: dict[str, str | None]) -> dict[str, str | None]:
    return {key: (None if value == "" else value) for key, value in row.items()}
