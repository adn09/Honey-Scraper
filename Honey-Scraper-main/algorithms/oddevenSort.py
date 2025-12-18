def odd_even_sort(self,arr,start,end,cols):
    is_sorted = False

    while not is_sorted:
        is_sorted = True
        for i in range(0, end-1, 2):
            if self.min(arr[i + 1],arr[i],cols)==True:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                is_sorted = False
            self.progress.emit(0)
        for i in range(1, end-1, 2):
            if self.min(arr[i + 1],arr[i],cols)==True:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                is_sorted = False
            self.progress.emit(0)
    print('here')
    return arr

