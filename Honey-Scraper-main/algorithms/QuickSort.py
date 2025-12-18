def partition(self,array, start, end,cols):
    pivot = array[end]
    i = start

    for j in range(start, end):
        if self.min(array[j] ,pivot,cols)==True:
            array[i], array[j] = array[j], array[i]
            i += 1
    array[i], array[end] = array[end], array[i]
    self.progress.emit(0)
    return i

def QuickSort(self,array,low,high,cols):
    if low<high:
        p1=self.partition(array,low,high,cols)
        self.QuickSort(array,low,p1-1,cols)
        self.QuickSort(array,p1+1,high,cols)
    return array