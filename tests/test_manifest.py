import pytest

from hansori.exceptions import ManifestError
from hansori.manifest import AudioRecord, build_manifest


def test_manifest_total_duration():
    manifest = build_manifest(
        [AudioRecord(id="a", audio_path="a.wav", transcript="안녕", duration=1.5)]
    )
    assert manifest.total_duration() == 1.5


def test_duplicate_ids_rejected():
    with pytest.raises(ManifestError):
        build_manifest(
            [
                AudioRecord(id="a", audio_path="a.wav", transcript="x"),
                AudioRecord(id="a", audio_path="b.wav", transcript="y"),
            ]
        )
