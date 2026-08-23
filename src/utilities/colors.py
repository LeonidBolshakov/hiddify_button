from collections import Counter

import numpy as np
from numpy.typing import NDArray
from PIL.Image import Image

from common.common_functions import set_window_hiddify, centre_rectangle, RGB, CountRGB

type RGBArray = NDArray[np.uint8]


class Colors:
    def __init__(self) -> None:
        x1, x2, y1, y2, image = self._get_coordinates_and_image_window_center()
        self.x1: int = x1
        self.x2: int = x2
        self.y1: int = y1
        self.y2: int = y2
        self.image: Image = image

    def count_all_colors_window_center(self) -> list[CountRGB]:
        counter: Counter[RGB] = Counter()

        count_internal_colors = self._count_internal_colors_window_center()

        for y in range(self.y1, self.y2):
            for x in range(self.x1, self.x2):
                pixel = self.image.getpixel((x, y))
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

    def _count_internal_colors_window_center(self) -> Counter[RGB]:
        colors = self._get_window_center_colors()
        internal_colors = self._select_internal_colors(colors)

        return self._count_internal_colors(internal_colors)

    def _get_window_center_colors(self) -> RGBArray:
        return np.asarray(
            self.image.crop((self.x1, self.y1, self.x2, self.y2)).convert("RGB"),
        )

    def _select_internal_colors(self, colors: RGBArray) -> RGBArray:
        center_colors = colors[1:-1, 1:-1]

        internal_mask = (
            np.all(center_colors == colors[1:-1, :-2], axis=2)
            & np.all(center_colors == colors[1:-1, 2:], axis=2)
            & np.all(center_colors == colors[:-2, 1:-1], axis=2)
            & np.all(center_colors == colors[2:, 1:-1], axis=2)
        )

        return center_colors[internal_mask]

    def _count_internal_colors(self, colors: RGBArray) -> Counter[RGB]:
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

    def _get_coordinates_and_image_window_center(
        self,
    ) -> tuple[int, int, int, int, Image]:
        window_hiddiufy = set_window_hiddify(
            program_name="Утилита для поиска цвета логотипа",
        )
        if not window_hiddiufy:
            raise SystemExit()

        window_hiddiufy.set_focus()
        image = window_hiddiufy.capture_as_image().convert("RGB")
        return *centre_rectangle(image), image
