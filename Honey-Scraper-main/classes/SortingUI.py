from PyQt5.uic import loadUi
from PyQt5.QtWidgets import QDialog,QTableWidgetItem
class SortingUI(QDialog):
    cols = ["identifier","title","by","topics","collections","description","year","views"]
    orders = ["Asc","Desc"]
    current_row = 0 
    columns_list = []
    def __init__(self):
        super(SortingUI, self).__init__()
        loadUi('views/Sorting.ui', self)
        self.AddLevel.clicked.connect(self.AddLevelIntoTheTable)
        self.DeleteLevel.clicked.connect(self.DeleteSelectedRow)
        self.ApplyButton.clicked.connect(self.setColumnList)
        # Connect the "Cancel" button's clicked signal to close the dialog
        self.CancelButton.clicked.connect(self.close)
        self.LoadTableWidget()

    def setColumnList(self):
        self.columns_list = []
        for i in range(self.tableWidget.rowCount()):
            column = self.tableWidget.item(i,0)
            order = self.tableWidget.item(i,1)
            if column:
                column = self.columnIndex(column.text())
                if order.text() == 'Desc':
                    order = 1
                else:
                    order = 0
                self.columns_list.append((column,order))
        self.accept()

    def columnIndex(self,columnName):
        for i in range(len(self.cols)):
            if columnName == self.cols[i]:
                return i
    def LoadTableWidget(self):
        self.tableWidget.setColumnCount(2)
        self.tableWidget.setRowCount(8)
        headers = ['Column','Order']
        self.model = None
        self.proxy_model = None
        self.sort_order = [False]*len(headers)
        for i in range(len(headers)):
            item = QTableWidgetItem(headers[i])
            self.tableWidget.setHorizontalHeaderItem(i,item)
        # Add cell click event to handle row selection
        self.tableWidget.cellClicked.connect(self.SelectRow)
        
    def SelectRow(self, row, col):
        # Select the clicked row
        self.tableWidget.selectRow(row)

    def DeleteSelectedRow(self):
        selected_row = self.tableWidget.currentRow()
        if selected_row >= 0:
            self.tableWidget.removeRow(selected_row)
            self.current_row -=1
    def AddLevelIntoTheTable(self):
        # Get the selected values from your combo boxes
        selected_column = self.columnComboBox.currentText()
        selected_order = self.orderComboBox.currentText()
        selected_column_index = self.columnComboBox.currentIndex()
        selected_order_index = self.orderComboBox.currentText()

        if selected_column in self.cols and selected_order in self.orders:
            # Add the selected column and order to the table
            self.tableWidget.setItem(self.current_row, 0, QTableWidgetItem(selected_column))
            self.tableWidget.setItem(self.current_row, 1, QTableWidgetItem(selected_order))
            self.current_row += 1