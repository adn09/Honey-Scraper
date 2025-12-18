from selenium import webdriver 
from selenium.webdriver.common.desired_capabilities import DesiredCapabilities 
import time 
import json 
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from urllib.request import urlopen 
import time
import re
import pandas as pd 
import os
import re
from PyQt5.QtCore import QObject, Qt, pyqtSignal,QThread, pyqtSlot
  
class scraper(QObject):
    progress = pyqtSignal(int)
    completed = pyqtSignal(int)
    statusMsg = pyqtSignal(str)
    error = pyqtSignal(str)
    limit = 0
    options = None
    progressCount = 0
    isPaused = False
    driver = None
    def __init__(self, parent: QObject | None = ...) -> None:
        super().__init__(parent)
        try:
            desired_capabilities = DesiredCapabilities.CHROME 
            desired_capabilities["goog:loggingPrefs"] = {"performance": "ALL"} 

            options = webdriver.ChromeOptions()
            options.add_argument("--ignore-certificate-errors") 
            options.add_argument("--headless")
            options.add_experimental_option('excludeSwitches', ['enable-logging'])
            options.add_argument("--log-level=3")
            options.set_capability('goog:loggingPrefs', {'performance': 'ALL'})
            self.options = options
        except:
            self.error.emit('Error setting arguments for driver')

    def do_work(self, n):
        self.progressCount = 0
        self.scrap(n)
        self.completed.emit(self.progressCount)

    def set_scraper_state(self,n):
        if n == 0:
            self.isPaused = False
        elif n == 1:
            self.isPaused = True
        

    def getLink(self,year,character): 
        try:
            service = Service()
            self.driver = webdriver.Chrome(service=service,options=self.options)
        except:
            self.error.emit('Error Initalizing Driver') 
        try:
            self.driver.get(f'https://archive.org/details/books?sort=title&and%5B%5D=year%3A%22{year}%22&and%5B%5D=firstTitle%3A{character}') 
        except:
            self.error.emit('Network error')
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        sleepCount = 0
        while(self.isPaused or sleepCount < 10):
            QThread.sleep(1)
            sleepCount+=1
        url = None
        for entry in self.driver.get_log('performance'):
            if str(entry).__contains__('backend'):
                urls = re.findall('"url":"([^"]*)"', str(entry))  
                for x in urls:
                    while(self.isPaused):
                        QThread.wait(100)
                    if str(x).__contains__('backend') and str(x).__contains__('filter_map'):
                            url = x
        return url

    def getData(self,link):
        try:
            self.statusMsg.emit('Scraping...')
            response = urlopen(link) 
        except:
            self.error.emit('Network error')
        jsonData = json.loads(response.read())
        hits = jsonData['response']['body']['hits']['hits']
        books = []
        for i in range(0,len(hits)):
            while(self.isPaused):
                QThread.sleep(1)
            base = jsonData['response']['body']['hits']['hits'][i]['fields']
            title = base['title']
            try:
                description = base['description']
            except:
                description = 'nil'
            identifier = base['identifier']
            try:
                year = base['year']
            except:
                year = 'nil'
            views = base['downloads']
            try:
                by = base['creator']
                by = ','.join(by)
            except:
                by = 'nil'
            try:
                topics = base['subject']
                topics = ','.join(topics)
            except:
                topics = 'nil'
            try:
                collections = base['collection']
                collections = ','.join(collections)
            except:
                collections = 'nil'
            books.append([identifier,title,by,topics,collections,description,year,views])
        self.progressCount += len(books)
        if self.progressCount <= self.limit:
            books_df = pd.DataFrame(books)
        else:
            books_df = pd.DataFrame(books[:-self.progressCount + self.limit])
            self.progressCount = self.limit
        books_df.to_csv(f'data.csv',index=False,header=False,mode='a')
        self.progress.emit((self.progressCount*100)//self.limit)


    def scrapChunk(self,link):
        endPage = self.getPages(link)
        for i in range(1,endPage+1):
            if self.progressCount >= self.limit:
                return
            while(self.isPaused):
                QThread.sleep(1)
            page = i
            link = re.sub('hits_per_page=[0-9]*&', 'hits_per_page=1000&', link)
            link = re.sub('&page=[0-9]*&', f'&page={page}&', link)
            self.getData(link)
            sleepCount = 0
            while(self.isPaused or sleepCount < 3):
                QThread.sleep(1)
                sleepCount+=1
    def getPages(self,link):
            link = re.sub('hits_per_page=[0-9]*&', 'hits_per_page=0&', link)
            link = re.sub('&page=[0-9]*&', f'&page={1}&', link)
            p = re.compile('\d{4}')
            year = p.findall(link)
            year = year[len(year)-2]
            self.statusMsg.emit('Getting Page Count...')
            response = urlopen(link) 
            jsonData = json.loads(response.read())
            elementsCount = jsonData['response']['body']['hits']['total']
            if elementsCount > 10000:
                pages = 10
            elif elementsCount%1000 !=0:
                pages = (elementsCount//1000) + 1
            else:
                pages = (elementsCount//1000)
            return pages
 
    def scrap(self,limit):
        year = 2023
        self.limit = limit
        while self.progressCount<limit:
            for i in range(26):
                while(self.isPaused):
                    QThread.sleep(0.1)
                if self.progressCount < self.limit:
                    sleepCount = 0
                    while(self.isPaused or sleepCount < 5):
                        QThread.sleep(1)
                        sleepCount+=1
                    x = chr(ord('A') + i)
                    
                    self.statusMsg.emit('Acquiring link')
                    link = self.getLink(str(year),x)
                    if link:
                        self.scrapChunk(link)
                    else:
                        self.error.emit('Error Acquiring base link')
            year-=1