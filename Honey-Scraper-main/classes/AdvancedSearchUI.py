from PyQt5.uic import loadUi
from classes.util import MsgBox
from PyQt5.QtWidgets import QDialog, QTableWidgetItem, QHeaderView
class AdvancedSearchUI(QDialog):
    cols = ["identifier","title","by","topics","collections","description","year","views"]
    operators = ["AND","OR","NOT"]
    current_row = 0
    searchTerm = []
    check = False
    def __init__(self):
        super(AdvancedSearchUI, self).__init__()
        loadUi('views/Advanced Search.ui', self)
        self.searchTerm = []
        self.current_row = 0
        #self.ColumnComboBox.currentIndexChanged.connect(self.AddColumnIntoTheTable)
        #self.OperatorColumnBox.currentIndexChanged.connect(self.AddOperatorIntoTheTable)
        self.AddButton.clicked.connect(self.AddLayerIntoTable)
        self.DeleteButton.clicked.connect(self.DeleteLayerIntoTable)
        self.ApplyButton.clicked.connect(self.setSearchTerm)
        self.CancelButton.clicked.connect(self.close)
        self.LoadTableWidget()

    def LoadTableWidget(self):
        self.tableWidget.setColumnCount(3)
        self.tableWidget.setRowCount(8)
        headers = ['Column','Order','String']
        self.model = None
        self.proxy_model = None
        self.sort_order = [False]*len(headers)
        for i in range(len(headers)):
            item = QTableWidgetItem(headers[i])
            self.tableWidget.setHorizontalHeaderItem(i,item)
        # Adjust column sizes to fit content without horizontal scrollbar
        self.tableWidget.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
    
    def setSearchTerm(self):
        self.accept()

    def AddLayerIntoTable(self):
        entered_string = self.stringLineEdit.text()
        if len(entered_string) == 0:
            MsgBox('Exception','Please enter any search term')
            return
        selected_column = self.ColumnComboBox
        if self.current_row != 0:
            selected_operator = self.OperatorColumnBox
            self.searchTerm.append((self.stringLineEdit.text(),None,None,None,selected_column.currentIndex(),selected_operator.currentText()))
        else:
            selected_operator = None
            self.searchTerm.append((self.stringLineEdit.text(),None,None,None,selected_column.currentIndex(),None))
        
        self.tableWidget.setItem(self.current_row, 0, QTableWidgetItem(selected_column.currentText()))
        if self.current_row != 0:
            self.tableWidget.setItem(self.current_row, 1, QTableWidgetItem(selected_operator.currentText()))
        self.tableWidget.setItem(self.current_row, 2, QTableWidgetItem(entered_string))
        self.stringLineEdit.clear()
        self.current_row += 1

    def DeleteLayerIntoTable(self):
        selected_row = self.tableWidget.currentRow()
        if selected_row >= 0:
            self.tableWidget.removeRow(selected_row)
            self.current_row -=1