"""
Quick Sort Algorithm
--------------------

Definition:
Quick Sort is a Divide and Conquer algorithm. It selects a "pivot"
element and partitions the array such that elements smaller than
the pivot are on the left, and larger elements are on the right.
It then recursively sorts the partitions.

Step-by-Step Process:
1. Choose Pivot:
   - Pick an element as pivot (commonly the last element).
2. Partition:
   - Rearrange elements so that:
     - Elements < pivot go to left
     - Elements > pivot go to right
3. Recurse:
   - Recursively apply Quick Sort to left and right partitions.

Pseudocode:
quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi-1)
        quick_sort(arr, pi+1, high)

Complexity:
- Best Case:    O(n log n)   (balanced partitions)
- Average Case: O(n log n)
- Worst Case:   O(n^2)       (already sorted array with poor pivot choice)
- Space:        O(log n)     (recursive stack)

Key Points:
- Not stable by default.
- Very efficient in practice.
- Variants use random pivot to avoid worst-case.
"""

def partition(arr, low, high):
    pivot = arr[high]  # choose last element as pivot
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)
        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)
    return arr


# Example usage
if __name__ == "__main__":
    data = [10, 7, 8, 9, 1, 5]
    print("Quick Sort - Unsorted:", data)
    quick_sort(data, 0, len(data) - 1)
    print("Quick Sort - Sorted:  ", data)




