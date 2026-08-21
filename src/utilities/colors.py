from collections import Counter

import numpy as np
from PIL.Image import Image

from common.common_functions import set_window, centre_rectangle, RGB, CountRGB


def determine_color_logo() -> list[CountRGB]:
    counter: Counter[RGB] = Counter()

    x1, x2, y1, y2, image = get_coordinates_and_image_window_center()
    for y in range(y1, y2):
        for x in range(x1, x2):
            pixel = image.getpixel((x, y))
            if not isinstance(pixel, tuple):
                continue
            r, g, b = pixel[:3]
            counter[(r, g, b)] += 1

    return counter.most_common()


def get_coordinates_and_image_window_center() -> tuple[int, int, int, int, Image]:
    window_hiddiufy = set_window(
        program_name="Утилита для поиска цвета логотипа",
    )
    if not window_hiddiufy:
        raise SystemExit()

    window_hiddiufy.set_focus()
    image = window_hiddiufy.capture_as_image().convert("RGB")
    return *centre_rectangle(image), image


def determine_internal_colors_logo() -> list[CountRGB]:

    x1, x2, y1, y2, image = get_coordinates_and_image_window_center()
    colors = np.asarray(image[y1:y2, x1:x2])

    height, width, _ = colors.shape
    result = np.zeros((height, width), dtype=bool)

    center = colors[1:-1, 1:-1]

    result[1:-1, 1:-1] = (
        np.all(center == colors[1:-1, :-2], axis=2)  # слева
        & np.all(center == colors[1:-1, 2:], axis=2)  # справа
        & np.all(center == colors[:-2, 1:-1], axis=2)  # сверху
        & np.all(center == colors[2:, 1:-1], axis=2)  # снизу
    )
