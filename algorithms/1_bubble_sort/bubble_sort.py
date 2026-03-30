class BubbleSort:
    def __init__(self, data):
        self.data = data

    def sort(self):
        n = len(self.data)
        
        for i in range(n):
            swapped = False            
            for j in range(0, n - i - 1):
                if self.data[j] > self.data[j + 1]:
                    self.data[j], self.data[j + 1] = self.data[j + 1], self.data[j]
                    swapped = True
            
            if not swapped:
                break
        
        return self.data

class OptimizedBubbleSort2:
    def __init__(self, data):
        self.data = data

    def sort(self):
        n = len(self.data)
        
        while n > 0:
            last_swapped = 0
            for i in range(1, n):
                if self.data[i - 1] > self.data[i]:
                    self.data[i - 1], self.data[i] = self.data[i], self.data[i - 1]
                    last_swapped = i
            
            n = last_swapped
        
        return self.data


# Example usage
if __name__ == "__main__":
    numbers = [5, 3, 8, 4, 2]
    sorter = BubbleSort(numbers)
    sorted_numbers = sorter.sort()
    print("Sorted list:", sorted_numbers)