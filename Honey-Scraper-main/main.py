import sys
from PyQt5.uic import loadUi
from PyQt5.QtWidgets import *
from PyQt5 import QtCore, QtGui, QtWidgets
import csv
import pandas as pd
import time
import pywinstyles
import numpy as np
import sys
from PyQt5.QtCore import QThread, pyqtSignal 
from classes.scraper import scraper
from classes.TableModel import TableModel
from classes.SortingUI import SortingUI
from classes.AdvancedSearchUI import AdvancedSearchUI
from classes.Sorter import Sorter
from classes.util import MsgBox
from classes.Searcher import Searcher
        
class Mainwindow(QMainWindow):
    sorting_work_requested = pyqtSignal(int)
    scraping_work_requested = pyqtSignal(int)
    searcher_work_requested = pyqtSignal(int)
    startTime ,endTime = 0 ,0
    state = None
    cols = []
    searchTerm = []
    isBusy = False
    scraper ,scraper_thread = None , None
    def __init__(self):
        super(Mainwindow, self).__init__()
        loadUi("views/main.ui", self)
        self.advanceSearchFrame.hide()
        self.advanceFilterButton.clicked.connect(self.showAdvanceSearchFrame)
        self.advanceFilterApplyButton.clicked.connect(self.start_searcher)
        self.advanceFilterApplyButton.clicked.connect(self.hideAdvanceSearchFrame)
        self.state = self.labelState
        self.MultiColumnSortingButton.clicked.connect(self.executeSortingUI)
        self.advanceSearchButton.clicked.connect(self.executeAdvancedSearchUI)
        self.searchButton.clicked.connect(self.start_searcher)
        self.load_table()
        self.sortingButton.clicked.connect(self.start_single_column_sorter_thread)
        self.playButton.clicked.connect(self.start_scraper_thread)
        self.pauseButton.clicked.connect(self.pause_scraper)
        self.resumeButton.clicked.connect(self.resume_scraper)
        self.stopButton.clicked.connect(self.stop_scraper)

    def showAdvanceSearchFrame(self):
        self.advanceSearchFrame.show()
        self.tableView.hide()
        self.sideFrame.hide()
        self.searchFrame.hide()

    def hideAdvanceSearchFrame(self):
        self.advanceSearchFrame.hide()
        self.tableView.show()
        self.sideFrame.show()
        self.searchFrame.show()

    def executeSortingUI(self):
        sorting_page = SortingUI()
        if sorting_page.exec_():
            self.cols = sorting_page.columns_list
            self.start_multi_column_sorting_thread()


    def executeAdvancedSearchUI(self):
        AdvancedSearch_Page = AdvancedSearchUI()
        if AdvancedSearch_Page.exec_():
            self.searchTerm = AdvancedSearch_Page.searchTerm
            self.start_multi_layer_searcher()

    def load_table(self):
        file = open('scrapedData.csv', "r", encoding="utf-8")
        self.data = list(csv.reader(file))
        file.close()
        #changing data types of views to int
        for x in self.data:
            try:
                x[6] = int(x[6])
                x[7] = int(x[7])
            except:
                continue
        self.model = TableModel(self.data, self)
        self.tableView.setModel(self.model)
        header = self.tableView.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(5, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(6, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(7, QHeaderView.ResizeMode.ResizeToContents)
        self.elementsCountLabel.setText('entries: ' + str(len(self.data)))

        
    def init_sorter(self):
        self.sorter = Sorter(self.model, None)
        self.sorter_thread = QThread()
        self.sorter.moveToThread(self.sorter_thread)
        self.sorter.completed.connect(self.sorter_thread_complete)
        self.sorting_work_requested.connect(self.sorter.do_work)
        self.sorter_thread.start()

    def init_searcher(self):
        self.searcher = Searcher(self.model,self.data, None)
        self.searcher_thread = QThread()
        self.searcher.moveToThread(self.searcher_thread)
        self.searcher.completed.connect(self.searcher_thread_complete)
        self.searcher_work_requested.connect(self.searcher.do_work)
        self.searcher_thread.start()

    def init_scraper(self):
        self.scraper = scraper(None)
        self.scraper_thread = QThread()
        self.scraper.moveToThread(self.scraper_thread)
        self.scraper.completed.connect(self.scraper_thread_complete)
        self.scraper.progress.connect(self.scraper_progress)
        self.scraper.statusMsg.connect(self.scraper_messages)
        self.scraper.error.connect(self.scraper_error_handler)
        self.scraping_work_requested.connect(self.scraper.do_work)
        self.scraper_thread.start()

    def searcher_thread_complete(self, v):
        self.endTime = time.time()
        self.model.layoutChanged.emit()
        self.elementsCountLabel.setText('entries: ' + str(len(self.model.arraydata)))
        self.tableView.setEnabled(True)
        self.searcher_thread.quit()
        self.state.setText("Completed " + str(round((self.endTime - self.startTime)*1000,2)) + 'ms')
        self.isBusy = False

    def start_searcher(self):
        if self.isBusy:
            return
        if len(self.searchLineEdit.text()) == 0:
            self.model.arraydata = self.data[1:]
            self.model.layoutChanged.emit()
            self.elementsCountLabel.setText('entries: ' + str(len(self.model.arraydata)))
            return
        self.isBusy = True
        self.init_searcher()
        self.tableView.setEnabled(False)
        self.state.setText("Searching")
        self.startTime = time.time()
        contains,excludes,startWith,endWith = None,None,None,None
        if self.advanceSearchFrame.isVisible() == True:
            if len(self.containsLineEdit.text())>0:
                contains =  self.containsLineEdit.text()
            if len(self.excludesLineEdit.text())>0:
                excludes =  self.excludesLineEdit.text()
            if len(self.startWithLineEdit.text())>0:
                startWith =  self.startWithLineEdit.text()
            if len(self.endWithLineEdit.text())>0:
                endWith =  self.endWithLineEdit.text()
            self.searcher.searchData = [(contains,excludes,startWith,endWith,self.attributeComboBox_2.currentIndex(),None)]
        else:
            self.searcher.searchData = [(self.searchLineEdit.text(),None,None,None,-1,None)]
        self.searcher_work_requested.emit(0)

    def start_multi_layer_searcher(self):
        if self.isBusy:
            return
        self.isBusy = True
        self.init_searcher()
        self.tableView.setEnabled(False)
        self.state.setText("Searching")
        self.startTime = time.time()
        self.searcher.searchData = self.searchTerm
        self.searcher_work_requested.emit(0)
        
    def start_single_column_sorter_thread(self):
        if self.isBusy:
            return
        self.isBusy = True
        self.init_sorter()
        self.tableView.setEnabled(False)
        self.state.setText("Sorting")
        self.startTime = time.time()
        self.sorter.cols = [(self.attributeComboBox.currentIndex(),self.radioButton_2.isChecked())]
        self.sorting_work_requested.emit(self.sortingAlgorithmComboBox.currentIndex())
    
    def start_multi_column_sorting_thread(self):
        if self.isBusy:
            return
        self.isBusy = True
        self.init_sorter()
        self.sorter.cols = self.cols
        self.tableView.setEnabled(False)
        self.state.setText("Sorting")
        self.startTime = time.time()
        self.sorting_work_requested.emit(self.sortingAlgorithmComboBox.currentIndex())

    def sorter_thread_complete(self, v):
        self.endTime = time.time()
        self.model.layoutChanged.emit()
        self.tableView.setEnabled(True)
        self.sorter_thread.quit()
        self.state.setText("Completed " + str(round((self.endTime - self.startTime)*1000,2)) + 'ms')
        self.elementsCountLabel.setText('entries: ' + str(len(self.model.arraydata)))
        self.isBusy = False
    
    def scraper_messages(self,msg):
        self.scraperStatusLabel.setText(msg)

    def start_scraper_thread(self):
        if self.scraper:
            return
        try:
            self.init_scraper()
            self.progressBar.setValue(0)
            limit = self.limitTextBox.text()
            if len(limit)>1:
                limit = int(limit)
            else:
                limit = 1000000
            self.scraping_work_requested.emit(int(self.limitTextBox.text()))
            self.scraperStatusLabel.setText('Scraping...')
        except:
            MsgBox('Exception','Invalid Limit')

    def scraper_error_handler(self,msg):
        self.stop_scraper()
        MsgBox('Scraper Error',msg)

    def pause_scraper(self):
        if self.scraper:
            self.scraper.set_scraper_state(1)
            self.scraperStatusLabel.setText('Paused')

    def resume_scraper(self):
        if self.scraper:
            self.scraper.set_scraper_state(0)
            self.scraperStatusLabel.setText('Scraping...')

    def stop_scraper(self):
        if self.scraper_thread:
            self.scraper_thread.terminate()
            self.scraper = None
            self.scraperStatusLabel.setText('Stopped')

    def scraper_thread_complete(self,n):
        self.scraperStatusLabel.setText('Completed')
        self.stop_scraper()

    def scraper_progress(self,n):
        self.progressBar.setValue(n)

    
# main
app = QApplication(sys.argv)
window = Mainwindow()
pywinstyles.apply_style(window,"dark")
window.show()
sys.exit(app.exec_())
