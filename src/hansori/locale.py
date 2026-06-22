SUPPORTED_LANGUAGE_TAGS = {"ko", "ko-KR", "kor", "ko_kp", "ko-KP"}
DEFAULT_LANGUAGE_TAG = "ko-KR"


def normalize_language_tag(tag: str) -> str:
    """Return a normalized Korean language tag."""
    cleaned = tag.strip().replace("_", "-")
    if cleaned.lower() in {"ko", "kor"}:
        return "ko-KR"
    if cleaned.lower() == "ko-kp":
        return "ko-KP"
    if cleaned.lower() == "ko-kr":
        return "ko-KR"
    raise ValueError(f"unsupported Korean language tag: {tag}")
