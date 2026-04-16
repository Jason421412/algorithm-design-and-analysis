# =========================================
# BUBBLE SORT (冒泡排序)
# =========================================

# IDEA:
# Compare adjacent elements and swap if needed
# 比较相邻元素，如果顺序错就交换
#
# After each pass, the largest element "bubbles" to the end
# 每一轮，最大的元素会“冒泡”到最后

# TIME COMPLEXITY:
# Basic version:
#   Best: O(n^2)
#   Worst: O(n^2)
#   Average: O(n^2)
#
# Optimized version:
#   Best: O(n)      (when already sorted)
#   Worst: O(n^2)
#   Average: O(n^2)

# SPACE: O(1)  (in-place)

# STABLE: Yes (稳定排序)

# =========================================
# BUBBLE SORT - BASIC VERSION
# =========================================
def bubble_sort_basic(A):
    n = len(A)

    for i in range(n - 1):   # last pass not needed
        for j in range(0, n - i - 1):
            if A[j] > A[j + 1]:
                # swap adjacent elements
                A[j], A[j + 1] = A[j + 1], A[j]

    return A


# =========================================
# BUBBLE SORT - OPTIMIZED VERSION
# =========================================
def bubble_sort_optimized(A):
    n = len(A)

    for i in range(n - 1):
        swapped = False   # track if any swap happens

        for j in range(0, n - i - 1):
            if A[j] > A[j + 1]:
                A[j], A[j + 1] = A[j + 1], A[j]
                swapped = True

        # if no swap → already sorted → stop early
        if not swapped:
            break

    return A


# =========================================
# KEY TAKEAWAYS (考试重点)
# =========================================

# 1. Bubble Sort repeatedly swaps adjacent elements
#    冒泡排序通过相邻交换完成排序

# 2. Largest element moves to the end after each pass
#    每一轮最大值会移动到最后

# 3. Optimization using "swapped" reduces best case to O(n)
#    使用 swapped 优化后，最好情况变成 O(n)

# 4. Stable sorting algorithm (preserves order of equal elements)
#    稳定排序（相同元素顺序不变）