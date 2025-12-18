def BubbleSort(self, array, start, end, cols):
    for i in range(start, end):
        for j in range(i, end):
            if self.min(array[j],array[i],cols) == True:
                array[i], array[j] = array[j], array[i]
            self.progress.emit(0)
    return array