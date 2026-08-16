from collections import Counter

from src.common.common_functions import set_window, centre_rectangle


def get_common_colors() -> list[ColorCount]:
    colors: Counter[tuple[int, int, int]] = Counter()

    window = set_window("Hiddify")
    window.set_focus()
    image = window.capture_as_image()
    x1, x2, y1, y2 = centre_rectangle(image)

    for y in range(y1, y2):
        for x in range(x1, x2):
            pixel = image.getpixel((x, y))

            if not isinstance(pixel, tuple):
                continue

            r, g, b = pixel[:3]
            colors[(r, g, b)] += 1

    window.close()

    return sorted(colors.most_common(), key=lambda xx: xx[1], reverse=True)
