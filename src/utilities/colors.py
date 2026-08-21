from collections import Counter

import numpy as np
from numpy.typing import NDArray
from PIL.Image import Image

from common.common_functions import set_window, centre_rectangle, RGB, CountRGB

type RGBArray = NDArray[np.uint8]


def count_all_colors_window_center() -> list[CountRGB]:
    counter: Counter[RGB] = Counter()

    count_internal_colors = count_internal_colors_window_center()

    x1, x2, y1, y2, image = get_coordinates_and_image_window_center()
    for y in range(y1, y2):
        for x in range(x1, x2):
            pixel = image.getpixel((x, y))
            if not isinstance(pixel, tuple):
                continue
            r, g, b = pixel[:3]
            counter[(r, g, b)] += 1

    return [
        (
            rgb,
            total_count,
            count_internal_colors[rgb],
        )
        for rgb, total_count in counter.most_common()
    ]


def count_internal_colors_window_center() -> Counter[RGB]:
    colors = get_window_center_colors()
    internal_colors = select_internal_colors(colors)

    return count_internal_colors(internal_colors)


def get_window_center_colors() -> RGBArray:
    x1, x2, y1, y2, image = get_coordinates_and_image_window_center()

    return np.asarray(
        image.crop((x1, y1, x2, y2)).convert("RGB"),
    )


def select_internal_colors(colors: RGBArray) -> RGBArray:
    center_colors = colors[1:-1, 1:-1]

    internal_mask = (
        np.all(center_colors == colors[1:-1, :-2], axis=2)
        & np.all(center_colors == colors[1:-1, 2:], axis=2)
        & np.all(center_colors == colors[:-2, 1:-1], axis=2)
        & np.all(center_colors == colors[2:, 1:-1], axis=2)
    )

    return center_colors[internal_mask]


def count_internal_colors(colors: RGBArray) -> Counter[RGB]:
    unique_colors, counts = np.unique(
        colors,
        axis=0,
        return_counts=True,
    )

    color_counts: Counter[RGB] = Counter()

    for color, numpy_count in zip(
        unique_colors,
        counts,
        strict=True,
    ):
        r, g, b = color

        rgb: RGB = (
            int(r),
            int(g),
            int(b),
        )

        color_counts[rgb] = int(numpy_count)

    return color_counts


def get_coordinates_and_image_window_center() -> tuple[int, int, int, int, Image]:
    window_hiddiufy = set_window(
        program_name="Утилита для поиска цвета логотипа",
    )
    if not window_hiddiufy:
        raise SystemExit()

    window_hiddiufy.set_focus()
    image = window_hiddiufy.capture_as_image().convert("RGB")
    return *centre_rectangle(image), image
