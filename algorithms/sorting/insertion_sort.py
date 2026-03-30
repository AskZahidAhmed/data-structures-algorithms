"""
Insertion Sort Algorithm
------------------------

Definition:
Insertion Sort is a simple, comparison-based sorting algorithm.
It builds the final sorted array one item at a time by inserting
each element into its correct position among the previously sorted elements.

Step-by-Step Process:
1. Iteration Count:
   - Start from the 2nd element (index 1) and move through the array.
   - Assume the left portion (0...i-1) is sorted.
2. Pick Key:
   - Select the current element (key) to be inserted.
3. Compare & Shift:
   - Compare key with elements in the sorted portion.
   - Shift all elements greater than key one position to the right.
4. Insert:
   - Insert the key into its correct position.

Pseudocode:
for i from 1 to n-1:
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        arr[j+1] = arr[j]
        j = j - 1
    arr[j+1] = key

Complexity:
- Best Case:    O(n)    (already sorted array, only 1 comparison per pass)
- Average Case: O(n^2)  (half elements need shifting on average)
- Worst Case:   O(n^2)  (reverse sorted, maximum shifts)
- Space:        O(1)    (in-place)

Key Points:
- Stable sorting algorithm (maintains order of equal elements).
- Efficient for small arrays or nearly sorted arrays.
- Used in practice for small datasets and as part of hybrid algorithms (e.g., Timsort).
"""

def insertion_sort(arr):
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        # Move elements greater than key one step ahead
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# Example usage
if __name__ == "__main__":
    data = [12, 11, 13, 5, 6]
    print("Unsorted:", data)
    sorted_data = insertion_sort(data)
    print("Sorted:", sorted_data)
