def Merge(self, array, p, q, r, cols):
    # Extracting L and R arrays
    L = array[p:q]
    R = array[q:r]

    array = []
    LIndex, RIndex = 0, 0
    # appending L and R elements to array in ascending order
    while LIndex < len(L) and RIndex < len(R):
        if self.min(L[LIndex],R[RIndex],cols) == True:
            array.append(L[LIndex])
            LIndex += 1
        else:
            array.append(R[RIndex])
            RIndex += 1   
        #
    # Appending any remaining elements to the array
    while LIndex < len(L):
        # self.progress.emit(1)
        array.append(L[LIndex])
        LIndex += 1
    while RIndex < len(R):
        # self.progress.emit(1)
        array.append(R[RIndex])
        RIndex += 1

    return array

def MergeSort(self, array, start, end, cols):
    # Base Condition
    self.progress.emit(0)
    if end - start == 1:
        return array[start:end]
    # Dividing array into two halves
    middle = int((start + end)/2)
    L = self.MergeSort(array, start, middle, cols)
    R = self.MergeSort(array, middle, end, cols)

    # Appending L and R to a new Array to pass it to Merge function
    unsortedArray = []
    for x in L:
        unsortedArray.append(x)
    for x in R:
        unsortedArray.append(x)

    # starting, middle and ending indices of new array
    start = 0
    end = len(unsortedArray)
    middle = int(end/2)

    # Returing sorted array
    sortedStuff = self.Merge(unsortedArray, start, middle, end, cols)
    return sortedStuff