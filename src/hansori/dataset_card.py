from __future__ import annotations

from .manifest import Manifest


def render_dataset_card(manifest: Manifest, *, title: str = "Korean speech dataset") -> str:
    """Render a compact Markdown dataset card."""
    lines = [
        f"# {title}",
        "",
        "## Summary",
        "",
        f"Records: {len(manifest.records)}",
        f"Duration: {manifest.total_duration():.2f}s",
        "",
        "## Splits",
    ]
    for name, records in sorted(manifest.by_split().items()):
        duration = sum(item.duration or 0.0 for item in records)
        lines.append(f"- {name}: {len(records)} records, {duration:.2f}s")
    lines.append("")
    lines.append("## Notes")
    lines.append("Review consent, licensing, and speaker privacy before release.")
    return "\n".join(lines) + "\n"
