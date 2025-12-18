from PyQt5.QtCore import QObject,pyqtSignal
class Sorter(QObject):
    progress = pyqtSignal(int)
    completed = pyqtSignal(int)
    cols = None
    def __init__(self, model, parent: QObject | None = ...) -> None:
        super().__init__(parent)
        self.model = model
        self.data = model.arraydata.copy()

    from algorithms.BubbleSort import BubbleSort 
    from algorithms.MergeSort import MergeSort,Merge
    from algorithms.InsertionSort import InsertionSort
    from algorithms.ShellSort import ShellSort
    from algorithms.SelectionSort import SelectionSort
    from algorithms.oddevenSort import odd_even_sort
    from algorithms.CombSort import CombSort,getNextGap
    from algorithms.QuickSort import QuickSort,partition
    from algorithms.CountingSort import CountingSort

    def do_work(self, n):
        if len(self.cols) > 0:
            if n == 0:
                self.model.arraydata = self.MergeSort(self.data, 0, len(self.data), self.cols)
            elif n == 1:
                self.model.arraydata = self.BubbleSort(self.data, 0, len(self.data), self.cols)
            elif n == 2:
                self.model.arraydata = self.InsertionSort(self.data,0,len(self.data),self.cols)
            elif n == 3:
                self.model.arraydata = self.ShellSort(self.data,0,len(self.data),self.cols)
            elif n == 4:
                self.model.arraydata = self.SelectionSort(self.data,0,len(self.data),self.cols)
            elif n == 5:
                self.model.arraydata = self.odd_even_sort(self.data,0,len(self.data),self.cols)
            elif n == 6:
                self.model.arraydata = self.CombSort(self.data,self.cols)
            elif n == 7:
                self.model.arraydata = self.QuickSort(self.data,0,len(self.data)-1,self.cols)
            elif n == 8:
                if len(self.cols) == 1 and self.cols[0][0] >= 6:
                    self.model.arraydata=self.CountingSort(self.data,0,len(self.data),self.cols)
        self.completed.emit(1)

    def min(self,a,b,cols):
        for i in range(len(cols)):
            if cols[i][1] == 0:
                if a[cols[i][0]]<b[cols[i][0]]:
                    return True
                if a[cols[i][0]]>b[cols[i][0]]:
                    return False
            else:
                if a[cols[i][0]]>b[cols[i][0]]:
                    return True
                if a[cols[i][0]]<b[cols[i][0]]:
                    return False
        if cols[i][0] == 0:
            return True
        else:
            return False   