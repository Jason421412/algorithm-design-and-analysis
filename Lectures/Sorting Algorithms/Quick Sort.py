# =========================================
# QUICK SORT
# =========================================
#
# IDEA:
# Choose a pivot, partition the array so that:
# - elements <= pivot go to the left
# - elements > pivot go to the right
# Then recursively sort the left and right parts.
#
# Quick Sort uses divide and conquer.
#
# TIME:
# Best: O(n log n)
# Average: O(n log n)
# Worst: O(n^2)
#
# SPACE:
# O(log n) average recursion stack
# O(n) worst recursion stack
#
# STABLE:
# No
#
# IN-PLACE:
# Yes (ignoring recursion stack)


def partition(A, low, high):
    pivot = A[high]          # choose last element as pivot
    i = low - 1              # boundary of smaller elements

    for j in range(low, high):
        if A[j] <= pivot:
            i += 1
            A[i], A[j] = A[j], A[i]

    # place pivot in correct position
    A[i + 1], A[high] = A[high], A[i + 1]
    return i + 1


def quick_sort(A, low, high):
    if low < high:
        pi = partition(A, low, high)   # pivot index

        quick_sort(A, low, pi - 1)     # sort left part
        quick_sort(A, pi + 1, high)    # sort right part

    return A