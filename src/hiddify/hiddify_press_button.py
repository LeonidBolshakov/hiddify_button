import time
from collections.abc import Callable

from pywinauto.mouse import click
from PIL.Image import Image
from pywinauto.application import WindowSpecification

from common.common_functions import centre_rectangle, set_window_hiddify
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(r"C:\Temp\hiddify_debug.log")


def debug_log(message: str) -> None:
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a", encoding="utf-8") as file:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")
        file.write(f"{timestamp}  {message}\n")


DISCONNECTED_LOGO_COLOR = (74, 77, 139)
CONNECTED_LOGO_COLOR = (68, 163, 52)
COLOR_TOLERANCE = 5
MIN_LOGO_PIXELES = 600


def is_disconnected_logo_color(r: int, g: int, b: int) -> bool:
    return is_color_in_logo(r, g, b, DISCONNECTED_LOGO_COLOR)


def is_connected_logo_color(r: int, g: int, b: int) -> bool:
    return is_color_in_logo(r, g, b, CONNECTED_LOGO_COLOR)


def is_color_in_logo(r: int, g: int, b: int, color: tuple[int, int, int]) -> bool:
    return (
        abs(r - color[0]) <= COLOR_TOLERANCE
        and abs(g - color[1]) <= COLOR_TOLERANCE
        and abs(b - color[2]) <= COLOR_TOLERANCE
    )


def find_connect_button(
    image: Image, is_logo_color: Callable[[int, int, int], bool]
) -> tuple[int, int] | None:
    x1, x2, y1, y2 = centre_rectangle(image)

    y_min = None
    y_max = None

    count_logo_color = 0
    for y in range(y1, y2):
        for x in range(x1, x2):
            pixel = image.getpixel((x, y))
            if not isinstance(pixel, tuple):
                continue

            r, g, b = pixel[:3]
            if is_logo_color(r, g, b):
                count_logo_color += 1
                if y_min is None:
                    y_min = y

                y_max = y

    if y_min is None or y_max is None:
        return None

    if count_logo_color < MIN_LOGO_PIXELES:
        return None

    center_x = image.width // 2
    center_y = (y_min + y_max) // 2

    return center_x, center_y


def find_connect_button_in_window(
    param_window,
    is_logo_color: Callable[[int, int, int], bool],
) -> tuple[int, int] | None:
    image = param_window.capture_as_image()
    return find_connect_button(image, is_logo_color)


def wait_until_hiddify_connected(param_window: WindowSpecification) -> None:
    while True:
        btn = find_connect_button_in_window(
            param_window,
            is_connected_logo_color,
        )

        if btn is not None:
            return

        time.sleep(0.2)


def wait_for_connect_button(
    param_window: WindowSpecification,
) -> tuple[int, int] | None:
    for _ in range(20):
        btn = find_connect_button_in_window(
            param_window,
            is_disconnected_logo_color,
        )

        if btn is not None:
            return btn

        time.sleep(0.2)

    return None


def set_focus_with_retry(
    window: WindowSpecification,
    attempts: int = 10,
    delay: float = 0.5,
) -> None:
    for attempt in range(attempts):
        try:
            window.set_focus()
            return
        except (RuntimeError, pywintypes.error) as error:
            is_focus_error = (
                isinstance(error, pywintypes.error)
                and error.funcname == "SetForegroundWindow"
            )
            no_active_desktop = (
                isinstance(error, RuntimeError)
                and "active desktop" in str(error).lower()
            )

            if not (is_focus_error or no_active_desktop):
                raise

            if attempt == attempts - 1:
                raise

            time.sleep(delay)


def main():
    window_hiddify = set_window_hiddify(program_name="Нажатие на кнопку Hiddify")

    if not window_hiddify:
        raise SystemExit()

    set_focus_with_retry(window_hiddify)

    button = wait_for_connect_button(window_hiddify)

    rect = window_hiddify.rectangle()

    if button is not None:
        button_x, button_y = button

        click(
            button="left",
            coords=(
                rect.left + button_x,
                rect.top + button_y,
            ),
        )

        wait_until_hiddify_connected(window_hiddify)

    window_hiddify.close()


if __name__ == "__main__":
    main()
