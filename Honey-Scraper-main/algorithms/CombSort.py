def getNextGap(self, gap):  
    # Shrink gap by Shrink factor
    gap = (gap * 10) // 13
    if gap < 1:
        return 1
    return gap

def CombSort(self, arr, cols):
    n = len(arr)
    gap = n
    swapped = True
    while gap != 1 or swapped:  #loop condition
        gap = self.getNextGap(gap)  # Use self to call the method
        swapped = False
        for i in range(0, n - gap):
            if self.min(arr[i+gap],arr[i],cols):
                arr[i], arr[i + gap] = arr[i + gap], arr[i]
                swapped = True
            self.progress.emit(0)
    return arr