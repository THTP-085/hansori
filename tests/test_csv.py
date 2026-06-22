from hansori.manifest import AudioRecord, Manifest, build_manifest


def test_csv_roundtrip(tmp_path):
    path = tmp_path / "m.csv"
    manifest = build_manifest(
        [AudioRecord(id="a", audio_path="a.wav", transcript="안녕", duration=1)]
    )
    manifest.to_csv(path)
    assert Manifest.from_csv(path).records[0].id == "a"
