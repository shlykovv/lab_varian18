import os
import uuid
from math import pi

import numpy as np
from PIL import Image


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


def process_image(
    source_filename: str,
    upload_folder: str,
    result_folder: str,
    function_name: str,
    direction: str,
    period: float,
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

    result_filename = f"result_{uuid.uuid4().hex}.png"
    result_path = os.path.join(result_folder, result_filename)

    result_image.save(result_path)

    return result_filename