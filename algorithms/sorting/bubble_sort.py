"""
bubble Sort Algorithm
------------------------

Simplest sorting algorithm. Iterates over the list, in each iteration it compares elements in pairs 
and keeps swapping them such that the larger element is moved towards the end of the list.

Step-by-Step Process:

Iteration Count:
- We need at most (n-1) passes (where n is the size of the array).
- After each pass, the largest element "bubbles up" to its correct position at the end.

Swapping:
- Compare each pair of adjacent elements arr[j] and arr[j+1].
- If arr[j] > arr[j+1], swap them.

Nested Loops:
- Outer loop runs (n-1) times.
- Inner loop runs (n-i-1) times in the i-th pass (because last i elements are already sorted).

Pseudocode:
for i from 0 to n-1:
    for j from 0 to n-i-2:
        if arr[j] > arr[j+1]:
            swap(arr[j], arr[j+1])

"""



def bubble_sort(arr):
    n = len(arr)
    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
        
        if swapped:
            swapped=False
        else:
            break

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


if __name__ == '__main__':
    arr1 = [5,9,2,1,67,34,88,34]
    arr2 = [1,2,3,4,2]
    arr3 = ["mona", "dhaval", "aamir", "tina", "chang"]

    bubble_sort(arr1)
    print(arr1)

    bubble_sort(arr2)
    print(arr2)

    bubble_sort(arr3)
    print(arr3)
