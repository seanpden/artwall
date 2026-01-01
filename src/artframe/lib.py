from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path

CANVAS_WIDTH = 3440
CANVAS_HIEGHT = 1440
MAX_PAINTING_WIDTH = CANVAS_WIDTH // 3
MAX_PAINTING_HEIGHT = CANVAS_HIEGHT // 3

BASE_COLOR = (30, 30, 46)
CRUST_COLOR = (17, 17, 27)


def scale_to_fit(img: Image.Image, max_width: int, max_height: int) -> Image.Image:
    original_width, original_height = img.size
    width_ratio = max_width / original_width
    height_ratio = max_height / original_height

    scale_ratio = min(width_ratio, height_ratio)

    new_width = int(original_width * scale_ratio)
    new_height = int(original_height * scale_ratio)

    return img.resize((new_width, new_height), Image.Resampling.LANCZOS)


def create_wallpaper(
    painting_path: Path,
    output_path: Path,
    blur_padding: int = 16,
    blur_radius: int = 12,
) -> Path:
    # open painting
    painting = Image.open(painting_path).convert("RGB")

    # resize painting
    painting = scale_to_fit(painting, MAX_PAINTING_WIDTH, MAX_PAINTING_HEIGHT)
    paint_x = (CANVAS_WIDTH - painting.width) // 2
    paint_y = (CANVAS_HIEGHT - painting.height) // 2

    # create painting shadow
    shadow_rect_width = blur_padding + painting.width
    shadow_rect_height = blur_padding + painting.height

    # To emulate the disabled clipping GIMP feature
    shadow_clip_extension = blur_radius * 2
    shadow_width = shadow_rect_width + (shadow_clip_extension * 2)
    shadow_height = shadow_rect_height + (shadow_clip_extension * 2)

    shadow = Image.new("RGBA", (shadow_width, shadow_height), (0, 0, 0, 0))
    shadow_draw = ImageDraw.Draw(shadow)

    rect_coords = [
        shadow_clip_extension,
        shadow_clip_extension,
        shadow_clip_extension + shadow_rect_width,
        shadow_clip_extension + shadow_rect_height,
    ]
    shadow_draw.rectangle(rect_coords, fill=CRUST_COLOR + (255,))

    # blur
    shadow = shadow.filter(ImageFilter.GaussianBlur(radius=blur_radius))
    shadow_x = paint_x - (blur_padding // 2) - shadow_clip_extension
    shadow_y = paint_y - (blur_padding // 2) - shadow_clip_extension

    # create canvas
    canvas = Image.new("RGB", (CANVAS_WIDTH, CANVAS_HIEGHT), BASE_COLOR)

    # add shadow
    canvas.paste(shadow, (shadow_x, shadow_y), shadow)

    # add painting
    canvas.paste(painting, (paint_x, paint_y))

    # save canvas
    canvas.save(output_path)
    return output_path
