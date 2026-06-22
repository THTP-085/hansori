from __future__ import annotations

import json
from pathlib import Path

import typer

from .captions import parse_srt, slice_long_cues, write_srt
from .dataset_card import render_dataset_card
from .manifest import Manifest
from .metrics import character_error_rate, syllable_error_rate, word_error_rate
from .reports import validate_manifest
from .romanize import romanize_rr
from .text import normalize_transcript

app = typer.Typer(help="Utilities for Korean speech dataset preparation.")


@app.command()
def normalize(text: str) -> None:
    """Normalize Korean transcript text."""
    typer.echo(normalize_transcript(text))


@app.command()
def romanize(text: str) -> None:
    """Romanize Korean text."""
    typer.echo(romanize_rr(text))


@app.command()
def metrics(reference: str, hypothesis: str, json_output: bool = False) -> None:
    """Compute WER, CER, and Korean syllable error rate."""
    payload = {
        "wer": word_error_rate(reference, hypothesis).rate,
        "cer": character_error_rate(reference, hypothesis).rate,
        "ser": syllable_error_rate(reference, hypothesis).rate,
    }
    if json_output:
        typer.echo(json.dumps(payload, ensure_ascii=False))
    else:
        typer.echo("\n".join(f"{key}: {value:.4f}" for key, value in payload.items()))


@app.command()
def validate(manifest_path: Path, strict: bool = False, json_output: bool = False) -> None:
    """Validate a JSONL manifest."""
    manifest = Manifest.from_jsonl(manifest_path)
    report = validate_manifest(manifest, strict=strict)
    if json_output:
        typer.echo(json.dumps(report.__dict__, ensure_ascii=False))
    else:
        typer.echo(report.to_markdown())
    if strict and report.warnings:
        raise typer.Exit(1)


@app.command()
def captions(input_path: Path, output_path: Path, max_duration: float = 8.0) -> None:
    """Split long SRT cues into shorter chunks."""
    cues = parse_srt(input_path.read_text(encoding="utf-8"))
    output_path.write_text(
        write_srt(slice_long_cues(cues, max_duration=max_duration)), encoding="utf-8"
    )


@app.command("dataset-card")
def dataset_card(
    manifest_path: Path, output_path: Path, title: str = "Korean speech dataset"
) -> None:
    """Render a compact Markdown dataset card."""
    output_path.write_text(
        render_dataset_card(Manifest.from_jsonl(manifest_path), title=title), encoding="utf-8"
    )
