from collections import Counter

from PIL import Image, ImageDraw

from src.common.common_functions import set_window, centre_rectangle

NUMBER_OF_MOST_COMMON = 10

type RGB = tuple[int, int, int]
type ColorCount = tuple[RGB, int]


def get_most_common_colors() -> list[ColorCount]:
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

    return colors.most_common(NUMBER_OF_MOST_COMMON)


def show_colors(colors: list[ColorCount]) -> None:

    width = 500
    row_height = 40

    image = Image.new("RGB", (width, row_height * len(colors)), "white")
    draw = ImageDraw.Draw(image)

    for i, (rgb, count) in enumerate(colors):
        y = i * row_height

        draw.rectangle(
            (0, y, 120, y + row_height),
            fill=rgb,
        )

        draw.text(
            (135, y + 10),
            f"{rgb}   {count}",
            fill=(0, 0, 0),
        )

    image.show()


if __name__ == "__main__":
    colors_main = get_most_common_colors()
    show_colors(colors_main)
