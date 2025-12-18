def CountingSort(self, array, start, end, cols):
    col = cols[0][0]
    converted_array = [[int(row[col]) for row in array[start:end]]]
    max_num = max(converted_array[0])
    output = [0] * len(converted_array[0])
    counting_array = [0] * (max_num + 1)
    for i in range(end - start):
        counting_array[converted_array[0][i]] += 1
        self.progress.emit(0)
    for i in range(1, len(counting_array)):
        counting_array[i] += counting_array[i - 1]
        self.progress.emit(0)
    for i in range(end - start - 1, -1, -1):
        output[counting_array[converted_array[0][i]] - 1] = array[start + i]
        counting_array[converted_array[0][i]] -= 1
        self.progress.emit(0)
    if cols[0][1] == 1:
        output.reverse()
    return output