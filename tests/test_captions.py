from hansori.captions import parse_srt, slice_long_cues, write_srt


def test_parse_and_write_srt():
    cues = parse_srt("1\n00:00:00,000 --> 00:00:02,000\n안녕하세요\n")
    assert cues[0].duration == 2
    assert "안녕하세요" in write_srt(cues)


def test_slice_long_cues():
    cues = parse_srt("1\n00:00:00,000 --> 00:00:10,000\n하나 둘 셋 넷 다섯 여섯\n")
    assert len(slice_long_cues(cues, max_duration=4)) > 1
