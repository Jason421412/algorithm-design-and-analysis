# Part 1: Display message
print("Hello Algorithm Design & Analysis!")

# Part 2: Comment
# This is a comment. It will not be executed.

# Part 3: Variable
x = "Algorithm is fun"
print(x)

# Part 4: Math
print(12 + 15)
print(15 - 12)
print(24 / 6)
print(9 * 3)

# Part 5: Logical
print(12 < 13)
print(12 > 13)
print(18 != 17)

# Part 6: Loop [range(start, stop, step)]
for x in range(2, 30, 4):
    print(x)

# Part 7.1: Array
animal = ["cat", "tiger", "horse"]
print(animal)

# Part 7.2: Sorting
numbers = [11, 3, 7, 5, 4]
numbers.sort()
print(numbers)

# Part 8.1: User input
name = input("What is your name: ")
age = int(input("How old are you: "))

year = (2022 - age) + 100

print(name + " will be 100 years old in the year " + str(year))

# Part 8.2: Even numbers

a = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# -------------------------
# Solution 1: Using filter + lambda
# -------------------------
even_list1 = list(filter(lambda x: x % 2 == 0, a))
print("Solution 1:", even_list1)


# -------------------------
# Solution 2: for + if + append (loop)
# -------------------------
even_list2 = []

for num in a:
    if num % 2 == 0:
        even_list2.append(num)

print("Solution 2:", even_list2)


# -------------------------
# Solution 3: List comprehension (Pythonic way) [expression for item in iterable if condition]
# -------------------------
even_list3 = [x for x in a if x % 2 == 0]
print("Solution 3:", even_list3)