from hansori.romanize import decompose_syllable, romanize_rr


def test_decompose_syllable():
    assert decompose_syllable("한") is not None


def test_romanize_rr():
    assert romanize_rr("한글") == "hangeul"
