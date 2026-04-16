# =========================================
# COUNTING SORT (计数排序)
# =========================================
#
# CORE IDEA:
# Count how many times each value appears, instead of comparing elements.
# 不靠元素之间比较大小，而是统计每个值出现的次数。
#
# Counting Sort is a NON-COMPARISON SORT.
# Counting Sort 是非比较排序。
#
# It works best when:
# 1. the data are integers
# 2. the value range is not too large
#
# 最适合：
# 1. 数据是整数
# 2. 值域不大
#
# -----------------------------------------
# IMPORTANT TERM: VALUE RANGE
# -----------------------------------------
# Value range = max_value - min_value + 1
# 值域 = 最大值 - 最小值 + 1
#
# Example:
# A = [1, 2, 2, 4, 3]
# min = 1, max = 4
# range = 4 - 1 + 1 = 4
#
# Counting Sort is efficient when the value range is small.
# 如果值域太大，就会浪费时间和空间。
#
# -----------------------------------------
# TIME AND SPACE COMPLEXITY
# -----------------------------------------
# Time:  O(n + k)
# Space: O(n + k)
#
# where:
# n = number of elements
# k = range of values / max possible value range used by count array
#
# 为什么不是只看 O(n)？
# Because besides scanning the input array, we also scan the count array.
# 因为除了扫描原数组，还要扫描 count array。
#
# -----------------------------------------
# STABILITY
# -----------------------------------------
# Basic simplified version:
# - good for understanding
# - usually not emphasized as stable
#
# Standard textbook version:
# - STABLE
# - uses prefix sum + right-to-left placement
#
# Stable means:
# Equal elements keep their original relative order.
# 稳定排序：相同元素排序后相对次序不变。
#
# =========================================
# VERSION 1: BASIC LEARNING VERSION
# =========================================
#
# IDEA:
# 1. Count frequency
# 2. Rebuild the sorted array directly
#
# 适合理解：
# - 最容易看懂
# - 最适合入门
#
# 不足：
# - 不是课本标准版
# - 没有 prefix sum
# - 没有“精确放位置”的过程
#
# Example:
# A = [4, 2, 2, 8, 3, 3, 1]
#
# count after counting:
# [0, 1, 2, 2, 1, 0, 0, 0, 1]
#
# rebuild result:
# [1, 2, 2, 3, 3, 4, 8]
#
def counting_sort_basic(A):
    if len(A) == 0:
        return A

    max_value = max(A)
    count = [0] * (max_value + 1)

    # count frequency
    for num in A:
        count[num] += 1

    # rebuild sorted array
    sorted_A = []

    for value in range(len(count)):
        for _ in range(count[value]):
            sorted_A.append(value)

    return sorted_A


# =========================================
# VERSION 2: STANDARD TEXTBOOK / EXAM VERSION
# =========================================
#
# This is the CLRS / textbook version.
# 这是课本标准版，也是考试最可能给的版本。
#
# Arrays used:
# A = input array
# B = output array
# C = count array
# k = maximum value
#
# 3 MAIN PHASES:
#
# Phase 1: initialize count array
# Phase 2: count frequencies
# Phase 3: prefix sum (cumulative count)
# Phase 4: place elements into correct output positions
#
# -----------------------------------------
# PHASE 1: INITIALIZE C
# -----------------------------------------
# Create C[0..k] and set all entries to 0.
#
# If k = 8:
# C = [0,0,0,0,0,0,0,0,0]
#
# -----------------------------------------
# PHASE 2: COUNT FREQUENCIES
# -----------------------------------------
# For each value x in A:
# C[x] += 1
#
# After this:
# C[i] = number of elements equal to i
#
# Example:
# A = [4,2,2,8,3,3,1]
# after counting:
# C = [0,1,2,2,1,0,0,0,1]
#
# Meaning:
# 0 appears 0 times
# 1 appears 1 time
# 2 appears 2 times
# 3 appears 2 times
# 4 appears 1 time
# 8 appears 1 time
#
# -----------------------------------------
# PHASE 3: PREFIX SUM / CUMULATIVE COUNT
# -----------------------------------------
# for i in range(1, k+1):
#     C[i] += C[i-1]
#
# After this:
# C[i] = number of elements less than or equal to i
# 现在 C[i] 不再是“等于 i 的个数”
# 而是“小于等于 i 的元素个数”
#
# Example:
# before prefix sum:
# C = [0,1,2,2,1,0,0,0,1]
#
# after prefix sum:
# C = [0,1,3,5,6,6,6,6,7]
#
# Meaning:
# C[3] = 5  -> there are 5 elements <= 3
# C[4] = 6  -> there are 6 elements <= 4
#
# This tells us the final position boundary of each value.
# 这一步让我们知道每个值在输出数组里的最终位置范围。
#
# -----------------------------------------
# PHASE 4: BUILD OUTPUT ARRAY B
# -----------------------------------------
# Traverse A from right to left:
#
# for j from n-1 downto 0:
#     B[C[A[j]] - 1] = A[j]
#     C[A[j]] -= 1
#
# Why "-1"?
# Because Python uses 0-based indexing.
# Python 下标从 0 开始，所以要减 1。
#
# Why go from right to left?
# Because this makes the algorithm STABLE.
# 因为从右往左扫描，才能保持稳定性。
#
# Example:
# suppose A[j] = 3 and currently C[3] = 5
# then 3 should go to B[4] in Python
#
# B[C[A[j]] - 1] = B[5 - 1] = B[4]
#
# then C[3] becomes 4
# if another 3 appears earlier, it will go to the left position
#
# -----------------------------------------
# WHY THIS VERSION IS BETTER
# -----------------------------------------
# Compared with the basic version:
# 1. It is stable
# 2. It is the textbook standard version
# 3. It is used in algorithms like radix sort
#
def counting_sort(A, k):
    n = len(A)
    B = [0] * n
    C = [0] * (k + 1)

    # Phase 1 + 2: count frequency
    for j in range(n):
        C[A[j]] += 1

    # Phase 3: prefix sum / cumulative count
    for i in range(1, k + 1):
        C[i] += C[i - 1]

    # Phase 4: build output array from right to left
    for j in range(n - 1, -1, -1):
        B[C[A[j]] - 1] = A[j]
        C[A[j]] -= 1

    return B


# =========================================
# DIFFERENCE BETWEEN THE TWO PYTHON VERSIONS
# =========================================
#
# 1. BASIC VERSION
# - easier to understand
# - count frequencies
# - rebuild directly
# - no prefix sum
# - no exact position calculation
#
# 2. STANDARD VERSION
# - textbook / exam version
# - count frequencies
# - use prefix sum
# - place each element into an exact position
# - stable
#
# Summary:
# Basic version = learning version
# Standard version = exam version
#
# =========================================
# VERY IMPORTANT EXAM POINTS
# =========================================
#
# 1. Counting Sort is a non-comparison sort.
#    计数排序是非比较排序。
#
# 2. Time complexity is O(n + k).
#    时间复杂度是 O(n + k)。
#
# 3. It is efficient only when the value range is small.
#    只有当值域较小时才高效。
#
# 4. Standard Counting Sort is stable.
#    标准计数排序是稳定的。
#
# 5. Prefix sum is the key step.
#    前缀和 / 累积和是最关键的一步。
#
# =========================================
# CLASSIC EXAMPLE FOR HAND TRACE
# =========================================
#
# A = [2, 5, 3, 0, 2, 3, 0, 3]
# k = 5
#
# Step 1: count frequency
# C after counting:
# [2, 0, 2, 3, 0, 1]
#
# Step 2: prefix sum
# C after prefix sum:
# [2, 2, 4, 7, 7, 8]
#
# Step 3: build output from right to left
# final B:
# [0, 0, 2, 2, 3, 3, 3, 5]
#
# =========================================
# OPTIONAL TEST
# =========================================
if __name__ == "__main__":
    arr1 = [4, 2, 2, 8, 3, 3, 1]
    print("Basic version:", counting_sort_basic(arr1))

    arr2 = [2, 5, 3, 0, 2, 3, 0, 3]
    print("Standard version:", counting_sort(arr2, 5))