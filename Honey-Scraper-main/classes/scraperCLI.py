from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from bs4 import BeautifulSoup
from selenium.webdriver.common.by import By
from urllib.request import urlopen 
import time
import pandas as pd 
import os
import re
import json
def getData(link,year):
    response = urlopen(link) 
    jsonData = json.loads(response.read())
    hits = jsonData['response']['body']['hits']['hits']
    books = []
    for i in range(0,len(hits)):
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
    books_df = pd.DataFrame(books)
    books_df.to_csv(f'data/year{year}.csv',index=False,header=False,mode='a')


def scrap(link,startPage,endPage):
    for i in range(startPage,endPage+1):
        page = i
        link = re.sub('hits_per_page=[0-9]*&', 'hits_per_page=1000&', link)
        link = re.sub('&page=[0-9]*&', f'&page={page}&', link)
        p = re.compile('\d{4}')
        year = p.findall(link)
        year = year[len(year)-2]
        getData(link,year)
        print(f'page: {page}')
        time.sleep(3)


link = input('Enter the link: ')
startPage = int(input('Enter start page: '))
endPage = int(input('Enter end page: '))
scrap(link,startPage,endPage)