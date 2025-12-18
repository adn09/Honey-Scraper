def SelectionSort(self,array, start, end,cols):
    for i in range(start, end):
        # Assuming Current index as index of smallest element
        minimumIndex = i

        # Iteratively checking and updating index of smallest element
        for j in range(i, end):
            if self.min(array[j],array[minimumIndex],cols) == True:
                minimumIndex = j
            self.progress.emit(0)

        # Swapping Elements
        array[i], array[minimumIndex] = array[minimumIndex], array[i]
    return array