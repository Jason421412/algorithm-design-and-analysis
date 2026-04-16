# =========================================
# SHELL SORT
# =========================================
#
# IDEA:
# Shell Sort is an improved version of Insertion Sort.
# It first sorts elements far apart using a gap,
# then gradually reduces the gap until it becomes 1.
#
# 核心思想：
# Shell Sort 是 Insertion Sort 的改进版。
# 先比较距离较远的元素，
# 再逐步缩小 gap，直到 gap = 1。
#
# Each pass performs a gapped insertion sort.
# 每一轮都是一个“带间隔的插入排序”。
#
# GAP SEQUENCE (simple version):
# n//2, n//4, n//8, ..., 1
#
# TIME:
# Worst: O(n^2)   (for simple gap sequence)
#
# SPACE:
# O(1)
#
# STABLE:
# No
#
# Is it in-place?
# Yes, generally Shell Sort is in-place because it only uses a small amount of extra space.
#
# NOTE:
# Final pass with gap = 1 is just normal insertion sort.


def shell_sort(A):
    n = len(A)
    gap = n // 2

    while gap > 0:
        # gapped insertion sort
        for i in range(gap, n):
            temp = A[i]
            j = i

            while j >= gap and A[j - gap] > temp:
                A[j] = A[j - gap]
                j -= gap

            A[j] = temp

        gap //= 2

    return A