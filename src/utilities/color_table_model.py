from typing import Any

from PyQt6.QtCore import QAbstractTableModel, QModelIndex, Qt
from PyQt6.QtGui import QColor

from common.common_functions import CountRGB


class ColorTableModel(QAbstractTableModel):
    HEADERS = (
        "Цвет",
        "RGB",
        "Всего",
        "Внутренних",
    )

    def __init__(self, colors: list[CountRGB]) -> None:
        super().__init__()
        self.colors = colors

    def rowCount(self, parent=QModelIndex()):
        return len(self.colors)

    def columnCount(self, parent=QModelIndex()):
        return 4

    def data(
        self,
        index: QModelIndex,
        role=Qt.ItemDataRole.DisplayRole,
    ) -> int | str | QColor | Qt.AlignmentFlag | None:

        if not index.isValid():
            return None

        (r, g, b), count_all, count_internal = self.colors[index.row()]

        if role == Qt.ItemDataRole.DisplayRole:
            match index.column():
                case 1:
                    return f"{r} : {g} : {b}"

                case 2:
                    return count_all

                case 3:
                    return count_internal

                case _:
                    return None

        if role == Qt.ItemDataRole.BackgroundRole:
            if index.column() == 0:
                return QColor(r, g, b)

        if role == Qt.ItemDataRole.TextAlignmentRole:
            if index.column() == 2:
                return Qt.AlignmentFlag.AlignRight

            if index.column() == 3:
                return Qt.AlignmentFlag.AlignRight

        return None

    def headerData(
        self,
        section: int,
        orientation: Qt.Orientation,
        role: int = Qt.ItemDataRole.DisplayRole,
    ) -> Any:
        if role != Qt.ItemDataRole.DisplayRole:
            return None

        if orientation == Qt.Orientation.Horizontal:
            if 0 <= section < len(self.HEADERS):
                return self.HEADERS[section]

        if orientation == Qt.Orientation.Vertical:
            return section + 1

        return None

    def sort(
        self,
        column: int,
        order: Qt.SortOrder = Qt.SortOrder.AscendingOrder,
    ) -> None:
        reverse = order == Qt.SortOrder.DescendingOrder

        match column:
            case 0 | 1:
                sorted_colors = sorted(
                    self.colors,
                    key=lambda row: row[0],
                    reverse=reverse,
                )
            case 2:
                sorted_colors = sorted(
                    self.colors,
                    key=lambda row: row[1],
                    reverse=reverse,
                )

            case 3:
                sorted_colors = sorted(
                    self.colors,
                    key=lambda row: row[2],
                    reverse=reverse,
                )
            case _:
                return

        self.layoutAboutToBeChanged.emit()
        self.colors[:] = sorted_colors
        self.layoutChanged.emit()
