from pathlib import Path

from PyQt6 import uic
from PyQt6.QtCore import QTimer, QModelIndex, pyqtSlot, Qt, QEventLoop
from PyQt6.QtWidgets import (
    QMainWindow,
    QTableView,
    QPushButton,
    QHeaderView,
    QApplication,
    QMessageBox,
)
from utilities.color_table_model import ColorTableModel
from utilities.colors import Colors


class MainWindow(QMainWindow):
    btnExit: QPushButton
    tableView: QTableView
    model: ColorTableModel

    def __init__(self):
        super().__init__()

        self.load_ui()
        self.check_ui()
        self.connects()
        self.init_table_view()

    def load_ui(self) -> None:
        ui_file = Path(__file__).with_name("show_collors.ui")
        uic.loadUi(ui_file, self)
        self.setWindowTitle("Утилита для выявления цвета логотипа")
        print("load_ui")

    def check_ui(self) -> None:
        assert isinstance(self.btnExit, QPushButton)
        assert isinstance(self.tableView, QTableView)

    def init_table_view(self) -> None:
        colors = Colors().count_all_colors_window_center()
        self.model = ColorTableModel(colors)
        self.tableView.setModel(self.model)
        horizontal_header = self.tableView.horizontalHeader()
        if horizontal_header is not None:
            horizontal_header.setSortIndicator(
                2,
                Qt.SortOrder.DescendingOrder,
            )
        self.tableView.setSortingEnabled(True)

        QTimer.singleShot(0, self.managing_column_widths)

    def managing_column_widths(self) -> None:
        header = self.tableView.horizontalHeader()
        if header is None:
            return

        self.tableView.resizeColumnsToContents()

        viewport = self.tableView.viewport()
        if viewport is None:
            return

        available_width = viewport.width()

        other_width = sum(
            header.sectionSize(column)
            for column in range(1, header.count())
            if not header.isSectionHidden(column)
        )

        first_width = header.sectionSize(0)
        new_first_width = max(first_width, available_width - other_width)

        header.resizeSection(0, new_first_width)
        header.setSectionResizeMode(QHeaderView.ResizeMode.Interactive)

    @pyqtSlot(QModelIndex)
    def table_clicked(self, index: QModelIndex) -> None:
        if not index.isValid():
            return

        value_index = self.model.index(index.row(), 1)
        value = self.model.data(value_index)
        if isinstance(value, str):
            self.text_to_clipboard(value)

    def text_to_clipboard(self, text: str) -> None:
        app = QApplication.instance()
        if app is None:
            return

        clipboard = QApplication.clipboard()
        if clipboard is None:
            return

        clipboard.setText(text)

        self.show_message(
            title="Буфер обмена",
            text=f"В буфер обмена выведен текст\n{text}",
            wait=3000,
        )

    def connects(self):
        self.btnExit.clicked.connect(self.close)
        self.tableView.clicked.connect(self.table_clicked)

    def show_message(self, title: str, text: str, wait: int) -> None:
        """
        Отображает всплывающее сообщение.
        Сообщение автоматически закрывается через заданное в параметре время.
        Параметры:
        text - текст выводимого сообщения
        wait - максимальное время нахождения сообщения на экране в мс
        """
        # Создаём окно сообщения
        msg_box = QMessageBox(self)
        msg_box.setStandardButtons(QMessageBox.StandardButton.Ok)
        # msg_box.setWindowModality(Qt.WindowModality.ApplicationModal)
        msg_box.setWindowModality(Qt.WindowModality.WindowModal)
        msg_box.setText(text)

        loop = QEventLoop()
        msg_box.finished.connect(loop.quit)

        timer = QTimer(msg_box)
        timer.setSingleShot(True)
        timer.timeout.connect(msg_box.accept)
        timer.start(max(0, wait))
        msg_box.show()
        loop.exec()
        timer.stop()
        msg_box.deleteLater()
