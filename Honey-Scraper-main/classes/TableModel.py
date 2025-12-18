from PyQt5 import QtCore
from PyQt5.QtCore import Qt
class TableModel(QtCore.QAbstractTableModel):
    def __init__(self, data, parent=None, *args):
        QtCore.QAbstractTableModel.__init__(self, parent, *args)
        self.arraydata = data[1:]
        self.columns = data[0]

    def headerData(self, section, orientation, role=QtCore.Qt.DisplayRole):
        if orientation == QtCore.Qt.Horizontal and role == QtCore.Qt.DisplayRole:
            return self.columns[section]
        return super().headerData(section, orientation, role)

    def rowCount(self, parent):
        return len(self.arraydata)

    def columnCount(self, parent):
        if self.rowCount(None) > 0:
            return len(self.arraydata[0])
        else:
            return 0

    def data(self, index, role):
        if not index.isValid():
            return QtCore.QVariant()
        elif role == Qt.TextAlignmentRole:
            return QtCore.QVariant(Qt.AlignLeft | Qt.AlignVCenter)
        elif role == Qt.DisplayRole:
            return QtCore.QVariant(str(self.arraydata[index.row()][index.column()]))
        return QtCore.QVariant()