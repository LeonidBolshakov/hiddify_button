from PyQt6 import uic
from PyQt6.QtWidgets import QMainWindow, QTableView, QPushButton

from src.utilities.color_table_model import ColorTableModel
from src.utilities.colors import get_common_colors


class MainWindow(QMainWindow):
    btnDown: QPushButton
    btnExit: QPushButton
    btnUp: QPushButton
    tableView: QTableView
    model: ColorTableModel

    def __init__(self):
        super().__init__()
        uic.loadUi("./show_collors.ui", self)
        self.check_name_ui()
        self.colors = get_common_colors()
        self.init_tableView()

    def check_name_ui(self):
        assert isinstance(self.btnDown, QPushButton)
        assert isinstance(self.btnUp, QPushButton)
        assert isinstance(self.btnExit, QPushButton)
        assert isinstance(self.tableView, QTableView)

    def init_tableView(self):
        self.model = ColorTableModel(self.colors)

        self.tableView.setModel(self.model)
        self.tableView.resizeColumnsToContents()
        self.tableView.setColumnWidth(0, 75)
