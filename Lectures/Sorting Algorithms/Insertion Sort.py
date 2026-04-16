# ================================
# INSERTION SORT (插入排序)
# ================================

# IDEA (核心思想):
# Take one element (key), insert into sorted left part
# 取一个元素（key），插入到左边已排序部分

# TIME COMPLEXITY:
# Best: O(n)      (already sorted)
# Worst: O(n^2)   (reverse order)
# Average: O(n^2)

# SPACE: O(1) (in-place)

# STABLE: Yes (稳定)

# KEY POINT:
# key = current element to insert
# shift elements > key to the right

def insertion_sort(A):
    for j in range(1, len(A)):
        key = A[j]              # current element
        i = j - 1

        while i >= 0 and A[i] > key:
            A[i+1] = A[i]      # shift right
            i = i - 1

        A[i+1] = key           # insert key