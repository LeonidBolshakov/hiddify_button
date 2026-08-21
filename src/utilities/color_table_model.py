from PyQt6.QtCore import QAbstractTableModel, QModelIndex, Qt
from PyQt6.QtGui import QColor

from common.common_functions import CountRGB


class ColorTableModel(QAbstractTableModel):
    def __init__(self, colors: list[CountRGB]) -> None:
        super().__init__()
        self.colors = colors

    def rowCount(self, parent=QModelIndex()):
        return len(self.colors)

    def columnCount(self, parent=QModelIndex()):
        return 3

    def data(
        self,
        index: QModelIndex,
        role=Qt.ItemDataRole.DisplayRole,
    ) -> int | str | QColor | None:

        if not index.isValid():
            return None

        (r, g, b), count = self.colors[index.row()]

        if role == Qt.ItemDataRole.DisplayRole:
            if index.column() == 1:
                return f"{r} : {g} : {b}"
            if index.column() == 2:
                return count

        if role == Qt.ItemDataRole.BackgroundRole:
            if index.column() == 0:
                return QColor(r, g, b)

        if role == Qt.ItemDataRole.TextAlignmentRole:
            if index.column() == 2:
                return Qt.AlignmentFlag.AlignRight

        return None
