# =========================================
# MERGE SORT
# =========================================
#
# IDEA:
# Divide the array into two halves, recursively sort each half,
# then merge the two sorted halves.
#
# Merge Sort uses divide and conquer.
#
# TIME:
# Best: O(n log n)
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
# No


def merge(A, left, mid, right):
    # create temporary subarrays
    L = A[left:mid + 1]
    R = A[mid + 1:right + 1]

    i = 0   # pointer for L
    j = 0   # pointer for R
    k = left  # pointer for A

    # merge while both subarrays have elements
    while i < len(L) and j < len(R):
        if L[i] <= R[j]:
            A[k] = L[i]
            i += 1
        else:
            A[k] = R[j]
            j += 1
        k += 1

    # copy remaining elements of L
    while i < len(L):
        A[k] = L[i]
        i += 1
        k += 1

    # copy remaining elements of R
    while j < len(R):
        A[k] = R[j]
        j += 1
        k += 1


def merge_sort(A, left, right):
    if left < right:
        mid = (left + right) // 2

        merge_sort(A, left, mid)
        merge_sort(A, mid + 1, right)
        merge(A, left, mid, right)

    return A