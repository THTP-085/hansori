from __future__ import annotations

import re
from dataclasses import dataclass

from .exceptions import CaptionError

_TIME_RE = re.compile(r"(?P<h>\d{2}):(?P<m>\d{2}):(?P<s>\d{2}),(?P<ms>\d{3})")


@dataclass(frozen=True)
class SrtCue:
    """One SubRip cue."""

    index: int
    start: float
    end: float
    text: str

    @property
    def duration(self) -> float:
        return max(0.0, self.end - self.start)


def parse_timestamp(value: str) -> float:
    match = _TIME_RE.fullmatch(value.strip())
    if not match:
        raise CaptionError(f"invalid SRT timestamp: {value}")
    return (
        int(match["h"]) * 3600
        + int(match["m"]) * 60
        + int(match["s"])
        + int(match["ms"]) / 1000
    )


def format_timestamp(seconds: float) -> str:
    millis = round(seconds * 1000)
    h, rem = divmod(millis, 3600_000)
    m, rem = divmod(rem, 60_000)
    s, ms = divmod(rem, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def parse_srt(text: str) -> list[SrtCue]:
    cues: list[SrtCue] = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [line.rstrip() for line in block.splitlines() if line.strip()]
        if len(lines) < 3:
            continue
        try:
            index = int(lines[0])
            start_raw, end_raw = [part.strip() for part in lines[1].split("-->")]
        except Exception as exc:
            raise CaptionError(f"invalid SRT block: {block}") from exc
        text_body = "\n".join(lines[2:])
        cues.append(SrtCue(index, parse_timestamp(start_raw), parse_timestamp(end_raw), text_body))
    return cues


def write_srt(cues: list[SrtCue]) -> str:
    blocks = []
    for i, cue in enumerate(cues, 1):
        blocks.append(
            f"{i}\n{format_timestamp(cue.start)} --> {format_timestamp(cue.end)}\n{cue.text}"
        )
    return "\n\n".join(blocks) + "\n"


def slice_long_cues(cues: list[SrtCue], *, max_duration: float = 8.0) -> list[SrtCue]:
    """Split long cues into evenly timed word chunks."""
    out: list[SrtCue] = []
    for cue in cues:
        if cue.duration <= max_duration or len(cue.text.split()) <= 1:
            out.append(cue)
            continue
        words = cue.text.split()
        pieces = max(2, round(cue.duration / max_duration))
        size = max(1, (len(words) + pieces - 1) // pieces)
        step = cue.duration / ((len(words) + size - 1) // size)
        for part, start_index in enumerate(range(0, len(words), size)):
            start = cue.start + part * step
            out.append(
                SrtCue(
                    len(out) + 1,
                    start,
                    min(cue.end, start + step),
                    " ".join(words[start_index : start_index + size]),
                )
            )
    return [SrtCue(i, cue.start, cue.end, cue.text) for i, cue in enumerate(out, 1)]
