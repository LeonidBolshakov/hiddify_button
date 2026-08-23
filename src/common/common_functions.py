import ctypes

from PIL.Image import Image
from pywinauto import Desktop
from pywinauto.application import WindowSpecification
import pywinauto.timings as pywin_timings

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 852
TITLE_HIDDIFY_WINDOW = "Hiddify"

type RGB = tuple[int, int, int]
type CountRGB = tuple[RGB, int, int]


def show_error(message: str, program_name: str) -> None:
    ctypes.windll.user32.MessageBoxW(
        0,
        message,
        program_name,
        0x10,
    )


def centre_rectangle(image: Image) -> tuple[int, int, int, int]:
    return (
        int(image.width * 0.30),
        int(image.width * 0.70),
        int(image.height * 0.20),
        int(image.height * 0.75),
    )


def set_window_hiddify(program_name: str) -> WindowSpecification | None:
    window = Desktop(backend="win32").window(title=TITLE_HIDDIFY_WINDOW)
    try:
        window.wait("exists", timeout=20)
    except pywin_timings.TimeoutError:
        show_error(
            TITLE_HIDDIFY_WINDOW + " не запущен",
            program_name,
        )
        return None

    window.move_window(
        x=100,
        y=100,
        width=WINDOW_WIDTH,
        height=WINDOW_HEIGHT,
    )

    return window
