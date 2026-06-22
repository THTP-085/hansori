from typer.testing import CliRunner

from hansori.cli import app


def test_cli_normalize():
    result = CliRunner().invoke(app, ["normalize", " 안녕  WORLD "])
    assert result.exit_code == 0
    assert "world" in result.stdout
