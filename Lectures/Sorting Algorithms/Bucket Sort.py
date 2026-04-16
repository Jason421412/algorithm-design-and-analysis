# =========================================
# BUCKET SORT
# =========================================
#
# IDEA:
# Distribute elements into buckets based on value,
# sort each bucket, then concatenate all buckets.
#
# Bucket Sort is usually used for numbers in the range [0, 1).
#
# TIME:
# Best / Average: O(n)
# Worst: O(n^2)
#
# SPACE:
# O(n)
#
# WORKS BEST WHEN:
# - input is uniformly distributed
# - values are in [0, 1)
#
# STEPS:
# 1. Create n empty buckets
# 2. Put each element into a bucket using floor(n * value)
# 3. Sort each bucket
# 4. Concatenate all buckets


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def bucket_sort(A):
    n = len(A)
    buckets = [[] for _ in range(n)]

    # distribute elements into buckets
    for value in A:
        index = int(n * value)
        buckets[index].append(value)

    # sort each bucket
    for bucket in buckets:
        insertion_sort(bucket)

    # concatenate buckets
    result = []
    for bucket in buckets:
        result.extend(bucket)

    return result