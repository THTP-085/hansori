from hansori.text import has_hangul, normalize_transcript


def test_normalize_transcript():
    assert normalize_transcript("  안녕!!!  WORLD ") == "안녕!!! world"


def test_has_hangul():
    assert has_hangul("abc 한글")
