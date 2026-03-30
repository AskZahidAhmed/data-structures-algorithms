"""
Selection Sort Algorithm
------------------------

Definition:
Selection Sort is a simple comparison-based sorting algorithm.
It repeatedly selects the smallest (or largest) element from the
unsorted portion of the array and places it in its correct position.

Step-by-Step Process:
1. Iteration Count:
   - Perform (n-1) passes (where n = array size).
   - After each pass, one element is placed in its correct position.
2. Find Minimum:
   - In each pass, scan the unsorted portion to find the minimum element.
3. Swap:
   - Swap the found minimum with the first element of the unsorted portion.
4. Nested Loops:
   - Outer loop runs (n-1) times.
   - Inner loop scans (n-i) elements.

Pseudocode:
for i from 0 to n-1:
    min_index = i
    for j from i+1 to n-1:
        if arr[j] < arr[min_index]:
            min_index = j
    swap(arr[i], arr[min_index])

Complexity:
- Best Case:    O(n^2)  (still compares all elements)
- Average Case: O(n^2)
- Worst Case:   O(n^2)
- Space:        O(1)    (in-place)

Key Points:
- Not stable (equal elements may change order).
- Performs fewer swaps than Bubble Sort (at most n swaps).
- Simple to implement, mainly used for teaching.
"""


def selection_sort(arr):
    n = len(arr)
    print(f"size of arr: {n}")
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        print(f"step {i} :: arr{i} : {arr[i]} :: arr{min_index} : {arr[min_index]}")
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr



if __name__ == "__main__":
    arr = [64, 25, 12, 22, 11]
    print("Unsorted:", arr)
    sorted_arr = selection_sort(arr)
    print("Sorted:", sorted_arr)
