from PIL import Image
from artframe import lib
from pathlib import Path

INPUT_DIR = Path(__file__).parent / "inputs"
INPUT_FILE = INPUT_DIR / "test_image.jpg"
OUTPUT_DIR = Path(__file__).parent / "outputs"
OUTPUT_FILE = OUTPUT_DIR / "processed_image.png"


def test_scale_to_fit():
    painting = Image.open(INPUT_FILE).convert("RGB")
    res = lib.scale_to_fit(painting, 1080, 1080)


def test_create_wallpaper():
    res = lib.create_wallpaper(INPUT_FILE, OUTPUT_FILE)
    assert res.exists()
