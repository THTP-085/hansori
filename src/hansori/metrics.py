from __future__ import annotations

from dataclasses import dataclass

from .text import normalize_transcript


@dataclass(frozen=True)
class ErrorRates:
    """Common ASR error rates."""

    substitutions: int
    insertions: int
    deletions: int
    reference_length: int

    @property
    def rate(self) -> float:
        if self.reference_length == 0:
            return 0.0 if self.insertions == 0 else 1.0
        return (self.substitutions + self.insertions + self.deletions) / self.reference_length


def edit_counts(reference: list[str], hypothesis: list[str]) -> ErrorRates:
    """Compute Levenshtein edit counts between token sequences."""
    rows = len(reference) + 1
    cols = len(hypothesis) + 1
    dp: list[list[tuple[int, int, int, int]]] = [
        [(0, 0, 0, 0) for _ in range(cols)] for _ in range(rows)
    ]
    for i in range(1, rows):
        cost, s, ins, d = dp[i - 1][0]
        dp[i][0] = (cost + 1, s, ins, d + 1)
    for j in range(1, cols):
        cost, s, ins, d = dp[0][j - 1]
        dp[0][j] = (cost + 1, s, ins + 1, d)
    for i in range(1, rows):
        for j in range(1, cols):
            if reference[i - 1] == hypothesis[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
                continue
            sub = dp[i - 1][j - 1]
            delete = dp[i - 1][j]
            insert = dp[i][j - 1]
            candidates = [
                (sub[0] + 1, sub[1] + 1, sub[2], sub[3]),
                (delete[0] + 1, delete[1], delete[2], delete[3] + 1),
                (insert[0] + 1, insert[1], insert[2] + 1, insert[3]),
            ]
            dp[i][j] = min(candidates, key=lambda item: item[0])
    _, s, ins, d = dp[-1][-1]
    return ErrorRates(s, ins, d, len(reference))


def character_error_rate(reference: str, hypothesis: str) -> ErrorRates:
    """Compute character error rate after transcript normalization."""
    return edit_counts(
        list(normalize_transcript(reference)), list(normalize_transcript(hypothesis))
    )


def word_error_rate(reference: str, hypothesis: str) -> ErrorRates:
    """Compute word error rate after transcript normalization."""
    return edit_counts(
        normalize_transcript(reference).split(), normalize_transcript(hypothesis).split()
    )


def syllable_error_rate(reference: str, hypothesis: str) -> ErrorRates:
    """Alias for Korean syllable-level error rate."""
    return character_error_rate(reference, hypothesis)
