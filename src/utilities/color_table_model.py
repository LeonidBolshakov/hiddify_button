from PyQt6.QtCore import QAbstractTableModel, QModelIndex, Qt
from PyQt6.QtGui import QColor

type RGB = tuple[int, int, int]
type ColorCount = tuple[RGB, int]


class ColorTableModel(QAbstractTableModel):
    def __init__(self, colors: list[ColorCount]):
        super().__init__()
        self.colors = colors

    def rowCount(self, parent=QModelIndex()) -> int:
        return len(self.colors)

    def columnCount(self, parent=QModelIndex()) -> int:
        return 3

    def data(
        self,
        index: QModelIndex,
        role: int = Qt.ItemDataRole.DisplayRole,
    ) -> int | str | QColor | None:
        if not index.isValid():
            return None

        rgb, count = self.colors[index.row()]

        if role == Qt.ItemDataRole.DisplayRole:
            if index.column() == 1:
                return f"{rgb[0]}:{rgb[1]}:{rgb[2]}"

            if index.column() == 2:
                return count

        if role == Qt.ItemDataRole.BackgroundRole:
            if index.column() == 0:
                return QColor(rgb[0], rgb[1], rgb[2])

        if role == Qt.ItemDataRole.EditRole:
            if index.column() == 1:
                return f"{rgb[0]}:{rgb[1]}:{rgb[2]}"

        return None

    def flags(self, index: QModelIndex) -> Qt.ItemFlag:
        return (
            Qt.ItemFlag.ItemIsEnabled
            | Qt.ItemFlag.ItemIsSelectable
            | Qt.ItemFlag.ItemIsEditable
        )
