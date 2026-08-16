import ctypes

from PIL.Image import Image
from pywinauto import Desktop
from pywinauto.application import WindowSpecification
import pywinauto.timings as pywin_timings

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 852


def show_error(message: str, programm_name: str) -> None:
    ctypes.windll.user32.MessageBoxW(
        0,
        message,
        programm_name,
        0x10,
    )


def centre_rectangle(image: Image) -> tuple[int, int, int, int]:
    return (
        int(image.width * 0.30),
        int(image.width * 0.70),
        int(image.height * 0.20),
        int(image.height * 0.75),
    )


def set_window(title: str) -> WindowSpecification | None:
    window = Desktop(backend="win32").window(title=title)
    try:
        window.wait("exists", timeout=20)
    except pywin_timings.TimeoutError:
        show_error(
            "Hiddify не запущен",
            "Программа нажатия кнопки Hiddify",
        )
        return None

    window.move_window(
        x=100,
        y=100,
        width=WINDOW_WIDTH,
        height=WINDOW_HEIGHT,
    )

    return window
