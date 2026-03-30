"""
Heap Sort Algorithm
-------------------

Definition:
Heap Sort is a comparison-based sorting algorithm that uses a
binary heap data structure. It builds a Max Heap (or Min Heap) and
repeatedly extracts the largest (or smallest) element to build the
sorted array.

Step-by-Step Process:
1. Build Max Heap:
   - Convert the array into a Max Heap (parent >= children).
   - This ensures the largest element is at the root.
2. Swap & Reduce Heap:
   - Swap the root (largest element) with the last element.
   - Reduce the heap size by one.
3. Heapify:
   - Restore the Max Heap property by heapifying the root.
4. Repeat:
   - Continue until the heap size becomes 1.

Pseudocode:
build_max_heap(arr)
for i from n-1 down to 1:
    swap(arr[0], arr[i])
    heapify(arr, 0, i)

Complexity:
- Best Case:    O(n log n)
- Average Case: O(n log n)
- Worst Case:   O(n log n)
- Space:        O(1)  (in-place)

Key Points:
- Not a stable sorting algorithm.
- Always O(n log n), unlike Quick Sort (which can degrade to O(n^2)).
- Often used when memory efficiency is important.
- Based on the "heap" (complete binary tree) data structure.
"""

def heapify(arr, n, i):
    """Helper function to maintain heap property"""
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    # Check if left child exists and is greater
    if left < n and arr[left] > arr[largest]:
        largest = left

    # Check if right child exists and is greater
    if right < n and arr[right] > arr[largest]:
        largest = right

    # If largest is not root, swap and continue heapifying
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(arr):
    n = len(arr)

    # Step 1: Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    # Step 2: Extract elements one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]  # Swap root with last
        heapify(arr, i, 0)

    return arr


# Example usage
if __name__ == "__main__":
    data = [12, 11, 13, 5, 6, 7]
    print("Unsorted:", data)
    sorted_data = heap_sort(data)
    print("Sorted:", sorted_data)
