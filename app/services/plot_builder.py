import os
import uuid

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


def create_color_distribution_plot(
    image_filename: str,
    image_folder: str,
    plot_folder: str,
    title: str,
) -> str:
    image_path = os.path.join(image_folder, image_filename)

    image = Image.open(image_path).convert("RGB")
    image_array = np.array(image)

    red_channel = image_array[:, :, 0].ravel()
    green_channel = image_array[:, :, 1].ravel()
    blue_channel = image_array[:, :, 2].ravel()

    plot_filename = f"plot_{uuid.uuid4().hex}.png"
    plot_path = os.path.join(plot_folder, plot_filename)

    plt.figure(figsize=(10, 6))

    plt.hist(red_channel, bins=256, alpha=0.5, label="Red")
    plt.hist(green_channel, bins=256, alpha=0.5, label="Green")
    plt.hist(blue_channel, bins=256, alpha=0.5, label="Blue")

    plt.title(title)
    plt.xlabel("Значение цвета")
    plt.ylabel("Количество пикселей")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()

    plt.savefig(plot_path)
    plt.close()

    return plot_filename