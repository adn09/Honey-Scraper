def ShellSort(self, arr,start, end, cols):
    gap = (start + end) // 2
    while gap > 0:
        for i in range(gap, end):
            temp = arr[i]
            j = i
            while j >= gap and self.min(temp,arr[j - gap],cols) == True:
                arr[j] = arr[j - gap]
                j = j - gap
                self.progress.emit(0)
            arr[j] = temp
        gap = gap // 2
    return arr