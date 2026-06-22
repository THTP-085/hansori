from __future__ import annotations

from dataclasses import dataclass, field

from .manifest import Manifest


@dataclass
class ValidationReport:
    """Human-readable validation summary."""

    records: int
    total_duration: float
    warnings: list[str] = field(default_factory=list)

    def to_markdown(self) -> str:
        lines = [
            "# Dataset validation report",
            "",
            f"- Records: {self.records}",
            f"- Total duration: {self.total_duration:.2f}s",
        ]
        if self.warnings:
            lines.append("- Warnings:")
            lines.extend(f"  - {warning}" for warning in self.warnings)
        else:
            lines.append("- Warnings: none")
        return "\n".join(lines) + "\n"


def validate_manifest(manifest: Manifest, *, strict: bool = False) -> ValidationReport:
    warnings: list[str] = []
    for record in manifest.records:
        if not record.normalized_transcript():
            warnings.append(f"{record.id}: empty normalized transcript")
        if record.duration is None:
            warnings.append(f"{record.id}: missing duration")
        elif record.duration <= 0:
            warnings.append(f"{record.id}: non-positive duration")
        if strict and record.sample_rate not in (16000, 22050, 44100, 48000):
            warnings.append(f"{record.id}: unusual sample rate {record.sample_rate}")
    return ValidationReport(len(manifest.records), manifest.total_duration(), warnings)
