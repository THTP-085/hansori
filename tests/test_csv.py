from hansori.manifest import AudioRecord, build_manifest, Manifest


def test_csv_roundtrip(tmp_path):
    path = tmp_path / "m.csv"
    build_manifest([AudioRecord(id="a", audio_path="a.wav", transcript="안녕", duration=1)]).to_csv(path)
    assert Manifest.from_csv(path).records[0].id == "a"
