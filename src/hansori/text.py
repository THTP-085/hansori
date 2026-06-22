from __future__ import annotations

import re
import unicodedata

_COMPAT_START = 0x3130
_COMPAT_END = 0x318F
_ALLOWED_PUNCT = "'.,?!:;%-"


def normalize_whitespace(text: str) -> str:
    """Collapse whitespace while preserving readable word boundaries."""
    return re.sub(r"\s+", " ", text).strip()


def fold_compat_jamo(text: str) -> str:
    """Normalize compatibility jamo and composed Hangul to NFC."""
    return unicodedata.normalize("NFC", unicodedata.normalize("NFKC", text))


def strip_control_chars(text: str) -> str:
    """Remove invisible control characters except common spacing."""
    return "".join(ch for ch in text if unicodedata.category(ch)[0] != "C" or ch in "	
")


def normalize_punctuation(text: str, *, keep: str = _ALLOWED_PUNCT) -> str:
    """Remove punctuation not usually useful for Korean ASR scoring."""
    out: list[str] = []
    for ch in text:
        category = unicodedata.category(ch)
        if category.startswith("P") and ch not in keep:
            out.append(" ")
        else:
            out.append(ch)
    return normalize_whitespace("".join(out))


def normalize_transcript(text: str, *, lowercase_ascii: bool = True) -> str:
    """Normalize transcript text before manifest validation or scoring."""
    cleaned = strip_control_chars(fold_compat_jamo(text))
    cleaned = normalize_punctuation(cleaned)
    if lowercase_ascii:
        cleaned = "".join(ch.lower() if "A" <= ch <= "Z" else ch for ch in cleaned)
    return normalize_whitespace(cleaned)


def has_hangul(text: str) -> bool:
    """Return true when text contains modern Hangul syllables."""
    return any("가" <= ch <= "힣" for ch in text)
