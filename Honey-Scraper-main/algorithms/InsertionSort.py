def InsertionSort(self,array, start, end, cols):
    for i in range(start, end):
        # Storing current element in key
        key = array[i]

        # first index to check is one less than i
        j = i - 1

        # Shifting elements to right till correct index for key is found
        while self.min(key,array[j],cols) == True and j >= 0:
            array[j+1] = array[j]
            j -= 1
            self.progress.emit(0)


        array[j+1] = key
    return array 