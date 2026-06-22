from hansori.manifest import AudioRecord, build_manifest
from hansori.reports import validate_manifest


def test_report_markdown():
    report = validate_manifest(build_manifest([AudioRecord(id="a", audio_path="a.wav", transcript="안녕", duration=1)]))
    assert "Records: 1" in report.to_markdown()
