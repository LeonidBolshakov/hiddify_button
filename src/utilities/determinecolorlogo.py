import sys
import warnings

# Обязательно до первого импорта pywinauto
setattr(sys, "coinit_flags", 2)  # COINIT_APARTMENTTHREADED
warnings.filterwarnings(
    "ignore",
    message=r"Apply externally defined coinit_flags: 2",
    category=UserWarning,
    module=r"pywinauto",
)

from PyQt6.QtWidgets import QApplication
from pywinauto import Desktop

from utilities.main_window import MainWindow
from common.common_functions import TITLE_HIDDIFY_WINDOW


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return_code = app.exec()
    close_hiddyfy_window()
    sys.exit(return_code)


def close_hiddyfy_window():
    all_windows = Desktop(backend="win32").windows()

    for window in all_windows:
        title = window.window_text()
        if title and title == TITLE_HIDDIFY_WINDOW:
            window.close()


if __name__ == "__main__":
    main()
