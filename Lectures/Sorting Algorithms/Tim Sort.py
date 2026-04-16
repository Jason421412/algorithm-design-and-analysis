# =========================================
# TIM SORT
# =========================================
#
# IDEA:
# Tim Sort is a hybrid sorting algorithm that combines
# Insertion Sort and Merge Sort.
#
# 核心思想：
# Tim Sort 是一种混合排序算法，
# 结合了 Insertion Sort 和 Merge Sort。
#
# It is designed to work very well on real-world data,
# especially when the array already contains some ordered parts.
#
# 它特别适合真实数据，
# 尤其是数组本身已经有一些“局部有序”的情况。
#
# -----------------------------------------
# CORE CONCEPT: RUN
# -----------------------------------------
# Tim Sort first finds small sorted segments called "runs".
# A run is a consecutive part of the array that is already sorted
# (or can be made sorted easily).
#
# Tim Sort 先找数组中已经有序的小段，叫做 run。
#
# Then:
# 1. Short runs are extended / sorted using Insertion Sort
# 2. Runs are merged together like Merge Sort
#
# 然后：
# 1. 短 run 用 Insertion Sort 处理
# 2. 再像 Merge Sort 那样把这些 run 合并起来
#
# -----------------------------------------
# WHY TIM SORT IS GOOD
# -----------------------------------------
# Real data is often not completely random.
# It may already contain sorted subsequences.
#
# 现实中的数据通常不是完全乱序，
# 经常会有一些本来就排好的片段。
#
# Tim Sort takes advantage of this.
# 它会利用这些已有顺序来加速排序。
#
# -----------------------------------------
# TIME:
# Best: O(n)
# Average: O(n log n)
# Worst: O(n log n)
#
# SPACE:
# O(n)
#
# STABLE:
# Yes
#
# IN-PLACE:
# No (strictly speaking, it uses extra space)
#
# -----------------------------------------
# WHY BEST CASE IS O(n)
# -----------------------------------------
# If the array is already mostly sorted,
# Tim Sort can detect long runs and do very little extra work.
#
# 如果数组本来就几乎有序，
# Tim Sort 能识别这些 run，
# 所以最好情况可以到 O(n)。
#
# -----------------------------------------
# RELATION TO OTHER SORTS
# -----------------------------------------
# Insertion Sort part:
# - good for small arrays / small runs
#
# Merge Sort part:
# - good for merging sorted runs efficiently
#
# 所以你可以记：
# Tim Sort = Insertion Sort + Merge Sort + 利用已有有序结构
#
# -----------------------------------------
# IMPORTANT EXAM POINTS
# -----------------------------------------
# 1. Tim Sort is a hybrid sorting algorithm.
# 2. It combines Insertion Sort and Merge Sort.
# 3. It is stable.
# 4. It performs very well on partially sorted data.
# 5. Best case can be O(n).
#
# -----------------------------------------
# NOTE
# -----------------------------------------
# Python's built-in sorted() and list.sort() use Tim Sort.
# Python 内建排序 sorted() 和 list.sort() 用的就是 Tim Sort.
#
# =========================================
# SIMPLE EDUCATIONAL VERSION
# =========================================
#
# This is NOT the full industrial Tim Sort.
# It is only a simplified learning version to show the idea:
# 1. sort small blocks with insertion sort
# 2. merge them progressively
#
# 这不是工业级完整 Tim Sort，
# 只是帮助你理解核心思想的简化版。


def insertion_sort_range(A, left, right):
    for i in range(left + 1, right + 1):
        key = A[i]
        j = i - 1
        while j >= left and A[j] > key:
            A[j + 1] = A[j]
            j -= 1
        A[j + 1] = key


def merge(A, left, mid, right):
    L = A[left:mid + 1]
    R = A[mid + 1:right + 1]

    i = 0
    j = 0
    k = left

    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            A[k] = L[i]
            i += 1
        else:
            A[k] = R[j]
            j += 1
        k += 1

    while i < len(L):
        A[k] = L[i]
        i += 1
        k += 1

    while j < len(R):
        A[k] = R[j]
        j += 1
        k += 1


def tim_sort(A):
    n = len(A)
    RUN = 32   # common small run size in simplified versions

    # Step 1: sort each small run using insertion sort
    for start in range(0, n, RUN):
        end = min(start + RUN - 1, n - 1)
        insertion_sort_range(A, start, end)

    # Step 2: merge runs like merge sort
    size = RUN
    while size < n:
        for left in range(0, n, 2 * size):
            mid = min(left + size - 1, n - 1)
            right = min(left + 2 * size - 1, n - 1)

            if mid < right:
                merge(A, left, mid, right)

        size *= 2

    return A