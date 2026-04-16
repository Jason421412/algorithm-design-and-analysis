# =========================================
# HEAP SORT
# =========================================
#
# IDEA:
# Build a max heap from the array.
# Then repeatedly move the largest element (root)
# to the end of the array, reduce the heap size,
# and heapify again.
#
# 核心思想：
# 先把数组建成 Max Heap（最大堆），
# 然后不断把堆顶最大值放到数组最后面，
# 缩小堆的范围，再重新调整堆。
#
# IMPORTANT:
# In a Max Heap:
# parent >= children
#
# 在最大堆里：
# 父节点 >= 子节点
#
# TIME:
# Best: O(n log n)
# Average: O(n log n)
# Worst: O(n log n)
#
# SPACE:
# O(1)
#
# STABLE:
# No
#
# IN-PLACE:
# Yes
#
# WHY O(n log n)?
# 1. Build heap: O(n)
# 2. We do (n-1) removals
# 3. Each heapify costs O(log n)
# Total = O(n log n)
#
# KEY POINT:
# Heap Sort first organizes data as a heap,
# not as a fully sorted array.
# The sorted order is produced by repeatedly
# extracting the maximum element.
#
# Heap Sort 先把数据整理成堆，
# 不是直接整理成有序数组。
# 最终有序结果是通过不断取出最大值形成的。


def heapify(A, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2

    # if left child is larger than root
    if left < n and A[left] > A[largest]:
        largest = left

    # if right child is larger than current largest
    if right < n and A[right] > A[largest]:
        largest = right

    # if root is not largest, swap and continue heapifying
    if largest != i:
        A[i], A[largest] = A[largest], A[i]
        heapify(A, n, largest)


def heap_sort(A):
    n = len(A)

    # Step 1: build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(A, n, i)

    # Step 2: extract elements one by one
    for i in range(n - 1, 0, -1):
        # move current root (largest) to the end
        A[0], A[i] = A[i], A[0]

        # heapify the reduced heap
        heapify(A, i, 0)

    return A