"""
Merge Sort Algorithm
--------------------

Definition:
Merge Sort is a Divide and Conquer algorithm. It divides the array
into halves, recursively sorts them, and then merges the two sorted halves.

Step-by-Step Process:
1. Divide:
   - Split the array into two halves until each subarray has 1 element.
2. Conquer:
   - Recursively sort each half.
3. Combine:
   - Merge two sorted halves into one sorted array.

Pseudocode:
merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]
        merge_sort(left_half)
        merge_sort(right_half)
        merge(left_half, right_half, arr)

Complexity:
- Best Case:    O(n log n)
- Average Case: O(n log n)
- Worst Case:   O(n log n)
- Space:        O(n)  (extra arrays for merging)

Key Points:
- Stable sorting algorithm.
- Guarantees O(n log n).
- Used in practice for linked lists and external sorting.
"""

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left_half = arr[:mid]
        right_half = arr[mid:]

        # Recursive calls
        merge_sort(left_half)
        merge_sort(right_half)

        # Merge process
        i = j = k = 0
        while i < len(left_half) and j < len(right_half):
            if left_half[i] <= right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1
    return arr


# Example usage
if __name__ == "__main__":
    data = [38, 27, 43, 3, 9, 82, 10]
    print("Merge Sort - Unsorted:", data)
    print("Merge Sort - Sorted:  ", merge_sort(data))

