# ----------------------------------------------------------------------------
# File        : array_module_dsa.py
# Author      : Zahid
# Created     : February 2026
# Description : Demonstrates usage of Python's array module (from array import array)
#               → memory efficient, homogeneous (same type), good for DSA problems
#               when you need fixed-type numeric data and want to save memory
# ----------------------------------------------------------------------------

from array import array
import sys


def print_header(title):
    """Helper to print nice section headers"""
    print("\n" + "=" * 70)
    print(f"  {title.upper()}")
    print("=" * 70)


def show_basic_creation_and_properties():
    """1. Creation + Important Properties"""
    print_header("1. Basic Creation & Properties")

    # Most common types used in DSA:
    #   'i' → signed int (usually 4 bytes)
    #   'I' → unsigned int
    #   'f' → float (4 bytes)
    #   'd' → double (8 bytes)
    #   'b' / 'B' → signed/unsigned byte (1 byte)
    #   Full list: print(array.typecodes)

    arr_int = array('i', [10, -20, 300, 45, -999])
    arr_float = array('f', [1.5, 2.78, -9.1, 0.0])
    arr_byte = array('B', [0, 255, 128, 64])           # unsigned bytes (0–255)

    print("Integer array ('i')  :", list(arr_int))     # list() to see nicely
    print("Float array ('f')    :", list(arr_float))
    print("Byte array ('B')     :", list(arr_byte))

    print("\nProperties:")
    print(f"  Typecode             : {arr_int.typecode}")
    print(f"  Item size (bytes)    : {arr_int.itemsize}")
    print(f"  Length               : {len(arr_int)}")
    print(f"  Memory (approx)      : {sys.getsizeof(arr_int)} bytes")
    print(f"  Compare with list    : {sys.getsizeof([10]*len(arr_int))} bytes (much more)")


def show_access_and_modification():
    """2. Access, Indexing, Slicing, Modify"""
    print_header("2. Access + Modification (like list but type-safe)")

    scores = array('i', [78, 92, 65, 88, 71, 95, 82])

    # Access
    print("First score          :", scores[0])
    print("Last score           :", scores[-1])
    print("Slice [2:5]          :", list(scores[2:5]))     # slicing → returns array

    # Modify (only same type allowed!)
    scores[3] = 100             # ok
    # scores[3] = 99.5          # TypeError! Must be int
    scores.append(97)
    scores.insert(0, 55)
    removed = scores.pop()      # removes & returns last
    scores.pop(1)               # remove by index

    print("After modifications  :", list(scores))


def show_common_dsa_operations():
    """3. Common DSA-style operations"""
    print_header("3. Common DSA Operations on array")

    nums = array('i', [64, 34, 25, 12, 22, 11, 90])

    # Sum, min, max (built-in functions work)
    print("Sum                  :", sum(nums))
    print("Min                  :", min(nums))
    print("Max                  :", max(nums))

    # Reverse (two ways)
    reversed_view = nums[::-1]              # slicing → new array
    nums.reverse()                          # in-place

    print("Reversed (in-place)  :", list(nums))
    print("Reversed (slice)     :", list(reversed_view))

    # Count occurrences
    print("Count of 25          :", nums.count(25))

    # Index of value
    try:
        idx = nums.index(90)
        print("Index of 90          :", idx)
    except ValueError:
        print("Value not found")


def show_memory_advantage_example():
    """4. Memory advantage demo (useful in large-scale DSA)"""
    print_header("4. Memory Advantage vs list")

    N = 1_000_000

    list_big = [0] * N
    array_big = array('i', [0] * N)     # signed int
    array_byte = array('B', [0] * N)    # unsigned byte → even smaller

    print(f"List of {N:,} ints     ≈ {sys.getsizeof(list_big) + N*28:,} bytes (rough)")
    print(f"array('i') of {N:,}    ≈ {sys.getsizeof(array_big) + N*array_big.itemsize:,} bytes")
    print(f"array('B') of {N:,}    ≈ {sys.getsizeof(array_byte) + N*array_byte.itemsize:,} bytes")

    print("\n→ array('i') usually ~4–6× more memory efficient than list for integers")


def main():
    print("PYTHON array MODULE – DSA Oriented Demo")
    print("=======================================\n")

    show_basic_creation_and_properties()
    show_access_and_modification()
    show_common_dsa_operations()
    show_memory_advantage_example()

    print("\n" + "-" * 70)
    print("Key Takeaways for DSA:")
    print("• Use array('i'/'f'/'d') when you need homogeneous numeric data")
    print("• Much better memory usage than list for large inputs")
    print("• Almost same interface as list (append, pop, indexing, slicing...)")
    print("• But: cannot mix types, slower for very small arrays")
    print("• For serious numeric/DSA/ML work → prefer numpy.ndarray")
    print("-" * 70)


if __name__ == "__main__":
    main()
