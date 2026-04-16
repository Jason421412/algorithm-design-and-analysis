# =========================================
# SELECTION SORT
# =========================================
#
# IDEA:
# Repeatedly find the minimum element from the unsorted part
# and place it at the front.
#
# 核心思想：
# 每一轮从“未排序部分”找最小值，
# 然后放到最前面。
#
# TIME:
# Best: O(n^2)
# Average: O(n^2)
# Worst: O(n^2)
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
# WHY ALWAYS O(n^2)?
# Because even if the array is already sorted,
# Selection Sort still scans the remaining unsorted part
# to find the minimum.
#
# 为什么永远是 O(n^2)？
# 因为即使数组已经有序，
# 它每一轮还是要把后面未排序部分全部扫一遍找最小值。
#
# KEY POINT:
# After pass i, position i contains the correct smallest element.
# 每一轮结束后，第 i 个位置都放好了当前应在那里的最小值。


def selection_sort(A):
    n = len(A)

    for i in range(n - 1):
        min_index = i

        # find the index of the minimum element
        for j in range(i + 1, n):
            if A[j] < A[min_index]:
                min_index = j

        # swap the found minimum with A[i]
        A[i], A[min_index] = A[min_index], A[i]

    return A