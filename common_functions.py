from PIL.Image import Image
from pywinauto import Desktop
from pywinauto.application import WindowSpecification

WINDOW_WIDTH = 800
WINDOW_HEIGHT = 852


def centre_rectangle(image: Image) -> tuple[int, int, int, int]:
    return (
        int(image.width * 0.30),
        int(image.width * 0.70),
        int(image.height * 0.20),
        int(image.height * 0.75),
    )


def set_window(title: str) -> WindowSpecification:
    window = Desktop(backend="win32").window(title=title)

    window.wait("exists", timeout=120)

    window.move_window(
        x=100,
        y=100,
        width=WINDOW_WIDTH,
        height=WINDOW_HEIGHT,
    )

    return window
