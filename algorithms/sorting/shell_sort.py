"""
Shell Sort Algorithm
--------------------

Definition:
Shell Sort is an improved version of Insertion Sort that allows the
exchange of far-apart elements. It sorts elements that are far apart
first and gradually reduces the gap between compared elements.
This helps to move elements closer to their final position faster.

Step-by-Step Process:
1. Gap Selection:
   - Start with a large gap (commonly n//2).
   - Reduce the gap in each iteration (e.g., gap //= 2).
2. Modified Insertion Sort:
   - For each gap, perform an insertion-sort-like process:
     compare elements that are 'gap' positions apart and shift them.
3. Reduce Gap:
   - Continue until the gap becomes 1.
   - Final pass (gap = 1) is a normal Insertion Sort but on a mostly sorted array.

Pseudocode:
gap = n // 2
while gap > 0:
    for i from gap to n-1:
        temp = arr[i]
        j = i
        while j >= gap and arr[j-gap] > temp:
            arr[j] = arr[j-gap]
            j -= gap
        arr[j] = temp
    gap = gap // 2

Complexity:
- Best Case:    O(n log n)   (with efficient gap sequence)
- Average Case: O(n^(3/2))   (depends on gap sequence)
- Worst Case:   O(n^2)       (in general, with poor gap choice)
- Space:        O(1)         (in-place)

Key Points:
- Generalization of Insertion Sort (faster for large arrays).
- Performance depends on choice of gap sequence.
- Not a stable algorithm.
- Common gap sequence: n/2, n/4, ..., 1 (Shell’s original sequence).
"""

def shell_sort(arr):
    n = len(arr)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i
            # Perform gapped insertion sort
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap
            arr[j] = temp
        gap //= 2
    return arr


# Example usage
if __name__ == "__main__":
    data = [12, 34, 54, 2, 3]
    print("Unsorted:", data)
    sorted_data = shell_sort(data)
    print("Sorted:", sorted_data)
