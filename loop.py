# Program demonstrating for loops in Python

# Example 1: Loop through a range of numbers
print("Example 1: Print numbers 1 to 5")
for i in range(1, 6):
    print(i)

print()

# Example 2: Loop through a list
print("Example 2: Loop through a list of fruits")
fruits = ["apple", "banana", "cherry", "date"]
for fruit in fruits:
    print(f"I like {fruit}")

print()

# Example 3: Loop with index using enumerate
print("Example 3: Loop with index")
colors = ["red", "green", "blue", "yellow"]
for index, color in enumerate(colors):
    print(f"{index}: {color}")

print()

# Example 4: Nested for loops (multiplication table)
print("Example 4: 3x3 Multiplication Table")
for i in range(1, 4):
    for j in range(1, 4):
        print(f"{i} x {j} = {i*j}", end="  ")
    print()

print()

# Example 5: Loop with string
print("Example 5: Loop through characters in a string")
word = "Python"
for char in word:
    print(char)
