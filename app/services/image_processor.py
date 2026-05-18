import os
import uuid
from math import pi
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont


def build_periodic_factor(
    height: int,
    width: int,
    function_name: str,
    direction: str,
    period: float,
) -> np.ndarray:
    if direction == "horizontal":
        coords = np.arange(width)
        values = 2 * pi * coords / period

        if function_name == "sin":
            factor = np.sin(values)
        else:
            factor = np.cos(values)

        factor = (factor + 1) / 2
        factor = factor[np.newaxis, :, np.newaxis]
        factor = np.repeat(factor, height, axis=0)

    else:
        coords = np.arange(height)
        values = 2 * pi * coords / period

        if function_name == "sin":
            factor = np.sin(values)
        else:
            factor = np.cos(values)

        factor = (factor + 1) / 2
        factor = factor[:, np.newaxis, np.newaxis]
        factor = np.repeat(factor, width, axis=1)

    return factor


def get_project_font(size: int = 32) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    base_dir = Path(__file__).parent.parent
    font_path = base_dir / "static" / "fonts" / "NotoSans-Regular.ttf"

    try:
        return ImageFont.truetype(str(font_path), size=size)
    except OSError:
        return ImageFont.load_default()


def add_text_to_image(
    image: Image.Image,
    user_text: str | None,
    user_date: str | None,
) -> Image.Image:
    lines = []

    if user_text:
        lines.append(user_text.strip())

    if user_date:
        lines.append(user_date.strip())

    if not lines:
        return image

    draw = ImageDraw.Draw(image)

    font_size = max(20, image.width // 32)
    font = get_project_font(size=font_size)

    text = "\n".join(lines)

    padding = 16
    margin = 24
    spacing = 8

    bbox = draw.multiline_textbbox(
        (0, 0),
        text,
        font=font,
        spacing=spacing,
    )

    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = margin
    y = image.height - text_height - margin - padding * 2

    draw.rectangle(
        [
            x - padding,
            y - padding,
            x + text_width + padding,
            y + text_height + padding,
        ],
        fill=(0, 0, 0),
    )

    draw.multiline_text(
        (x, y),
        text,
        fill=(255, 255, 255),
        font=font,
        spacing=spacing,
    )

    return image


def process_image(
    source_filename: str,
    upload_folder: str,
    result_folder: str,
    function_name: str,
    direction: str,
    period: float,
    user_text: str | None = None,
    user_date: str | None = None
) -> str:
    source_path = os.path.join(upload_folder, source_filename)

    image = Image.open(source_path).convert("RGB")
    image_array = np.array(image).astype(np.float32) / 255.0

    height, width, _ = image_array.shape

    factor = build_periodic_factor(
        height=height,
        width=width,
        function_name=function_name,
        direction=direction,
        period=period,
    )

    result_array = image_array * factor
    result_array = np.clip(result_array * 255, 0, 255).astype(np.uint8)

    result_image = Image.fromarray(result_array)

    result_image = add_text_to_image(
        image=result_image,
        user_text=user_text,
        user_date=user_date
    )

    result_filename = f"result_{uuid.uuid4().hex}.png"
    result_path = os.path.join(result_folder, result_filename)

    result_image.save(result_path)

    return result_filename