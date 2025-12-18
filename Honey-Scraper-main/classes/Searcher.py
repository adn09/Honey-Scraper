from PyQt5.QtCore import QObject,pyqtSignal
class Searcher(QObject):
    progress = pyqtSignal(int)
    completed = pyqtSignal(int)
    searchData = None
    def __init__(self, model,data, parent: QObject | None = ...) -> None:
        super().__init__(parent)
        self.model = model
        self.data = data
        
    def checkSearch(self,data,contains,excludes,startWith,endWith):
        if contains or excludes or startWith or endWith:
            predicate = True
        else:
            return False
        if contains:
            predicate = predicate and data.__contains__(contains.lower())
        if excludes:
            predicate = predicate and not data.__contains__(excludes.lower())
        if startWith:
            predicate = predicate and data.startswith(startWith.lower())
        if endWith:
            predicate = predicate and data.endswith(endWith.lower())
        return predicate

    def findElements(self,searchTerm):
        contains,excludes,startWith,endWith,column,operator = searchTerm
        entries = []
        for x in self.data[1:]:
            self.progress.emit(0)
            if column == -1:
                for y in x:
                    data = str(y).lower()
                    self.progress.emit(0)
                    predicate = self.checkSearch(data,contains,excludes,startWith,endWith)
                    if predicate == True:
                        entries.append(x)
                        break
            else:
                data = str(x[column]).lower()
                predicate = self.checkSearch(data,contains,excludes,startWith,endWith)
                if predicate == True:
                    entries.append(x)
        return entries

    def do_work(self, n):
        data = self.findElements(self.searchData[0])
        for i in range(1,len(self.searchData)):
            print(self.searchData)
            dataMerged = []
            data2 = self.findElements(self.searchData[i])
            if self.searchData[i][5] == 'AND':
                for j in range(len(data)):
                    for k in range(len(data2)):
                        if data[j] == data2[k]:
                            dataMerged.append(data[j])
                data = dataMerged
            elif self.searchData[i][5] == 'NOT':
                for j in range(len(data)):
                    flag = True
                    for k in range(len(data2)):
                        if data[j] == data2[k]:
                            flag = False
                            break
                    if flag:
                        dataMerged.append(data[j])
                data = dataMerged
            elif self.searchData[i][5] == 'OR':
                for j in range(len(data)):
                    dataMerged.append(data[j])
                for k in range(len(data2)):
                    flag = True
                    for j in range(len(data)):
                        if data[j] == data2[k]:
                            flag = False
                            break
                    if flag:
                        dataMerged.append(data2[k])
                data = dataMerged
        self.model.arraydata = data
        self.completed.emit(1)
