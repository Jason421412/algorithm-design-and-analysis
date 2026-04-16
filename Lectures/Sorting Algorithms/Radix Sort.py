# =========================================
# RADIX SORT
# =========================================
#
# IDEA:
# Sort numbers digit by digit from right to left
# (least significant digit to most significant digit)
# using a stable sorting algorithm.
#
# 核心思想：
# 按位数一位一位排序，
# 从最低位开始排到最高位，
# 并且每一轮都要用稳定排序。
#
# Radix Sort uses Counting Sort as a stable subroutine.
# Radix Sort 常用 Counting Sort 作为内部稳定排序。
#
# TIME: O(d(n + k))
# d = number of digits
# n = number of elements
# k = range of each digit (for decimal, k = 10)
#
# SPACE: O(n + k)
#
# STABLE: Yes, if inner counting sort is stable
# TYPE: Non-comparison sort


def counting_sort_by_digit(A, exp):
    n = len(A)
    output = [0] * n
    count = [0] * 10  # digits 0-9

    # count frequency of current digit
    for i in range(n):
        digit = (A[i] // exp) % 10
        count[digit] += 1

    # prefix sum
    for i in range(1, 10):
        count[i] += count[i - 1]

    # build output from right to left (stable)
    for i in range(n - 1, -1, -1):
        digit = (A[i] // exp) % 10
        output[count[digit] - 1] = A[i]
        count[digit] -= 1

    # copy back to A
    for i in range(n):
        A[i] = output[i]


def radix_sort(A):
    if len(A) == 0:
        return A

    max_value = max(A)
    exp = 1

    while max_value // exp > 0:
        counting_sort_by_digit(A, exp)
        exp *= 10

    return A