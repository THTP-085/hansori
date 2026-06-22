from hansori.metrics import character_error_rate, word_error_rate


def test_character_error_rate_exact():
    assert character_error_rate("안녕", "안녕").rate == 0


def test_word_error_rate_insert():
    assert word_error_rate("안녕", "안녕 하세요").insertions == 1
