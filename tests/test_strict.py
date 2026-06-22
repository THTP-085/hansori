from hansori.manifest import AudioRecord, build_manifest
from hansori.reports import validate_manifest


def test_strict_warns_sample_rate():
    manifest = build_manifest(
        [
            AudioRecord(
                id="a",
                audio_path="a.wav",
                transcript="안녕",
                duration=1,
                sample_rate=123,
            )
        ]
    )
    assert validate_manifest(manifest, strict=True).warnings
