# =========================================
# Q1 Linear Search
# =========================================

def linear_search(A, v):
    for i in range(len(A)):
        if A[i] == v:
            return i
    return None


# Test cases
numbers = [4, 7, 1, 9, 3]

print("Find 9:", linear_search(numbers, 9))   # Expected: 3
print("Find 6:", linear_search(numbers, 6))   # Expected: None