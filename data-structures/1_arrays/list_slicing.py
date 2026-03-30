# ====================================================
# Python List Slicing – [start:end:step] notation
# ====================================================

data = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
# indices:  0  1  2  3  4  5  6  7  8  9 10 11 12


# 1. Basic slicing – most common patterns
print("1. Basic examples:")
print(data[2:7])       # start=2, end=7 (7 not included)  → [2, 3, 4, 5, 6]
print(data[2:8:1])     # same as above, step explicitly 1
print(data[::])        # start=default(0), end=default(len), step=1 → whole list copy
print(data[:])         # exactly the same as [::] – most common way to copy list
print(data[::1])       # same again – explicit step=1


# 2. Stepping (skipping elements)
print("\n2. Using step:")
print(data[::2])       # every second element, starting from index 0 → [0,2,4,6,8,10,12]
print(data[1::2])      # every second element, but start from index 1 → [1,3,5,7,9,11]
print(data[::3])       # every third element → [0,3,6,9,12]
print(data[2::3])      # start at 2, then every 3rd → [2,5,8,11]


# 3. Negative step → going backwards (reversing)
print("\n3. Reversing with negative step:")
print(data[::-1])      # most popular way to reverse a list → [12,11,10,9,8,7,6,5,4,3,2,1,0]
print(data[::-2])      # every second element backwards → [12,10,8,6,4,2,0]
print(data[9::-1])     # from index 9 down to beginning → [9,8,7,6,5,4,3,2,1,0]
print(data[7:2:-1])    # from 7 down to (but not including) 2 → [7,6,5,4,3]


# 4. Using negative indices (count from the end)
print("\n4. Negative indexing examples:")
print(data[-4:])       # last 4 elements → [9,10,11,12]
print(data[:-4])       # everything except last 4 → [0,1,2,3,4,5,6,7,8]
print(data[-7:-2])     # from 7th from end to 2nd from end → [6,7,8,9,10]
print(data[-1::-1])    # from last element to first (same as [::-1])


# 5. Practical real-world slicing patterns
print("\n5. Useful patterns in real code:")

# Get first 5 elements
print("First 5:", data[:5])               # → [0,1,2,3,4]

# Get last 5 elements
print("Last 5: ", data[-5:])              # → [8,9,10,11,12]

# Skip header / footer (common when reading files)
print("Skip first 2 and last 1:", data[2:-1])  # → [2,3,4,5,6,7,8,9,10,11]

# Every other item (sampling)
print("Even indices:", data[::2])
print("Odd indices: ", data[1::2])

# Reverse copy without modifying original
reversed_copy = data[::-1]
print("Reversed copy:", reversed_copy)


# 6. Slice assignment (very powerful!)
print("\n6. Slice assignment examples:")

scores = [55, 62, 78, 45, 91, 83, 67]

# Replace range with new values (length can be different!)
scores[2:5] = [99, 88]          # replaces 3 values with 2 values
print("After replace 2:5 →", scores)   # [55, 62, 99, 88, 83, 67]

# Replace every second element
scores[::2] = [0, 0, 0, 0]      # must match number of elements!
print("After ::2 = ...  →", scores)

# Clear list using slice
scores[:] = []
print("After scores[:] = [] →", scores)   # []
