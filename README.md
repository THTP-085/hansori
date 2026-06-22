# Hansori

Hansori is a lightweight Python toolkit for Korean speech dataset preparation. It helps with transcript normalization, JSONL/CSV manifests, SubRip captions, dataset reports, and ASR-style error metrics.

## Install

```bash
pip install hansori
```

## Quick start

```bash
hansori normalize "  안녕  WORLD "
hansori romanize "한글"
hansori metrics "안녕하세요" "안녕 하세요" --json-output
hansori validate examples/manifest/sample.jsonl
```

## Python API

```python
from hansori import normalize_transcript, romanize_rr, word_error_rate

print(normalize_transcript("안녕 WORLD"))
print(romanize_rr("한글"))
print(word_error_rate("안녕하세요", "안녕 하세요").rate)
```

Hansori intentionally avoids model downloads. It fits preprocessing, evaluation, and dataset QA steps around ASR or multimodal experiments.
