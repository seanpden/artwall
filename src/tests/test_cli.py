from artframe.cli import cli
from click.testing import CliRunner
from pathlib import Path

INPUT_DIR = Path(__file__).parent / "inputs"
INPUT_FILE = INPUT_DIR / "test_image.jpg"
OUTPUT_DIR = Path(__file__).parent / "outputs"
OUTPUT_FILE = OUTPUT_DIR / "processed_image.png"


def test_cli():
    runner = CliRunner()
    res = runner.invoke(cli, [str(INPUT_FILE), "-o", str(OUTPUT_FILE)])
    assert res.exit_code == 0
