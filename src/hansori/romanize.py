from __future__ import annotations

S_BASE = 0xAC00
L_COUNT = 19
V_COUNT = 21
T_COUNT = 28
N_COUNT = V_COUNT * T_COUNT
S_COUNT = L_COUNT * N_COUNT

INITIAL = [
    "g",
    "kk",
    "n",
    "d",
    "tt",
    "r",
    "m",
    "b",
    "pp",
    "s",
    "ss",
    "",
    "j",
    "jj",
    "ch",
    "k",
    "t",
    "p",
    "h",
]
VOWEL = [
    "a",
    "ae",
    "ya",
    "yae",
    "eo",
    "e",
    "yeo",
    "ye",
    "o",
    "wa",
    "wae",
    "oe",
    "yo",
    "u",
    "wo",
    "we",
    "wi",
    "yu",
    "eu",
    "ui",
    "i",
]
FINAL = [
    "",
    "k",
    "k",
    "ks",
    "n",
    "n",
    "n",
    "t",
    "l",
    "lk",
    "lm",
    "lb",
    "ls",
    "lt",
    "lp",
    "lh",
    "m",
    "p",
    "ps",
    "t",
    "t",
    "ng",
    "t",
    "t",
    "k",
    "t",
    "p",
    "t",
]
COMPAT = {
    "ㄱ": "g",
    "ㄲ": "kk",
    "ㄴ": "n",
    "ㄷ": "d",
    "ㄸ": "tt",
    "ㄹ": "r",
    "ㅁ": "m",
    "ㅂ": "b",
    "ㅃ": "pp",
    "ㅅ": "s",
    "ㅆ": "ss",
    "ㅇ": "ng",
    "ㅈ": "j",
    "ㅉ": "jj",
    "ㅊ": "ch",
    "ㅋ": "k",
    "ㅌ": "t",
    "ㅍ": "p",
    "ㅎ": "h",
}


def decompose_syllable(ch: str) -> tuple[int, int, int] | None:
    """Return Hangul syllable indexes, or None for non-modern Hangul."""
    code = ord(ch) - S_BASE
    if 0 <= code < S_COUNT:
        return code // N_COUNT, (code % N_COUNT) // T_COUNT, code % T_COUNT
    return None


def romanize_char(ch: str) -> str:
    """Romanize one modern Hangul syllable or compatibility jamo."""
    parts = decompose_syllable(ch)
    if parts is None:
        return COMPAT.get(ch, ch)
    leading, vowel, trailing = parts
    return INITIAL[leading] + VOWEL[vowel] + FINAL[trailing]


def romanize_rr(text: str, *, separator: str = "") -> str:
    """Romanize Korean text using a compact Revised-Romanization style table."""
    chunks: list[str] = []
    for ch in text:
        if ch.isspace():
            chunks.append(" ")
        else:
            chunks.append(romanize_char(ch))
    joined = separator.join(chunks) if separator else "".join(chunks)
    return " ".join(joined.split())
