# ----------------------------------------------------------------------------
# File        : array_list_vs_numpy.py
# Author      : Zahid
# Created     : February 2025
# Description : Comparison and usage examples of:
#               1. Python built-in list (dynamic array)
#               2. NumPy ndarray (fixed-type, vectorized, high-performance array)
#
# Goal: Understand when to use list vs NumPy in DSA / data tasks
# ----------------------------------------------------------------------------

import time
import sys
import numpy as np


def print_header(title):
    """Print nice section separator"""
    print("\n" + "=" * 70)
    print(f"  {title.upper()}")
    print("=" * 70)


def demo_python_list():
    """Basic operations using Python list (most common dynamic array in Python)"""
    print_header("1. Python List – Dynamic Array")

    # Creation
    lst = [10, 7, 15, -3, 22, 8, 41, 19]

    print("List:", lst)
    print("Length:", len(lst))
    print("First:", lst[0], "  Last:", lst[-1])

    # Modify
    lst.append(99)
    lst.insert(2, 500)
    lst.pop()               # remove last
    lst[4] = 777

    print("After modifications:", lst)

    # Common tasks
    print("Sum:           ", sum(lst))
    print("Max:           ", max(lst))
    print("Min:           ", min(lst))
    print("Sorted copy:   ", sorted(lst))
    print("Reversed:      ", lst[::-1])

    # List comprehension (very Pythonic)
    squares = [x*x for x in lst if x > 0]
    print("Positive squares:", squares)


def demo_numpy_array():
    """Basic operations using NumPy ndarray"""
    print_header("2. NumPy ndarray – Vectorized Numeric Array")

    # Creation (most common ways)
    arr1 = np.array([10, 7, 15, -3, 22, 8, 41, 19])          # from list
    arr2 = np.arange(0, 50, 5)                               # like range()
    arr3 = np.zeros(8, dtype=int)                            # fixed size zeros
    arr4 = np.ones((3, 4), dtype=float)                      # 3×4 matrix

    print("From list:      ", arr1)
    print("arange:         ", arr2)
    print("Zeros (int):    ", arr3)
    print("Ones 3×4:\n", arr4)

    # Properties
    print("\nShape:         ", arr1.shape)
    print("Data type:     ", arr1.dtype)
    print("Size (bytes):  ", arr1.nbytes)
    print("List size*:    ", sys.getsizeof([0]*len(arr1)) + 8*len(arr1))  # rough

    # Vectorized operations (fast!)
    print("\narr1 * 2:      ", arr1 * 2)
    print("arr1 > 10:     ", arr1 > 10)
    print("arr1[arr1 > 10]:", arr1[arr1 > 10])             # boolean indexing

    # Math functions apply to whole array
    print("Mean:          ", np.mean(arr1))
    print("Std dev:       ", np.std(arr1))
    print("Sum:           ", np.sum(arr1))


def compare_performance():
    """Quick performance comparison – NumPy is usually much faster for math"""
    print_header("3. Performance: List vs NumPy (1 million elements)")

    N = 1_000_000
    lst = list(range(N))
    arr = np.arange(N)

    # Element-wise multiplication
    start = time.time()
    lst2 = [x * 2 for x in lst]
    list_time = time.time() - start

    start = time.time()
    arr2 = arr * 2
    numpy_time = time.time() - start

    print(f"List comprehension ×2 : {list_time:8.4f} seconds")
    print(f"NumPy vectorized ×2   : {numpy_time:8.4f} seconds")
    print(f"Speedup:              {list_time / numpy_time:.1f}x faster")


def two_dimensional_examples():
    """2D arrays – matrix operations"""
    print_header("4. 2D Arrays / Matrices")

    # List of lists (classic way)
    matrix_list = [
        [1,  2,  3],
        [4,  5,  6],
        [7,  8,  9]
    ]

    print("List of lists:")
    for row in matrix_list:
        print(row)

    # NumPy 2D array
    matrix_np = np.array(matrix_list)

    print("\nNumPy matrix:\n", matrix_np)
    print("Shape:       ", matrix_np.shape)
    print("Row 1:       ", matrix_np[0])
    print("Column 2:    ", matrix_np[:, 1])
    print("Diagonal:    ", np.diag(matrix_np))
    print("Transpose:\n", matrix_np.T)
    print("Matrix × 10:\n", matrix_np * 10)


def main():
    print("LIST vs NUMPY – Practical Comparison")
    print("====================================\n")

    demo_python_list()
    demo_numpy_array()
    compare_performance()
    two_dimensional_examples()

    print("\n" + "-" * 70)
    print("Quick Decision Guide:")
    print("• Small data, general purpose, interviews, no math   → use list")
    print("• Large data (>10k–100k+), math, statistics, ML      → use NumPy")
    print("• Need vectorized ops, broadcasting, linear algebra  → NumPy")
    print("• Memory critical + only integers → can also try array.array('i')")
    print("-" * 70)


if __name__ == "__main__":
    main()
