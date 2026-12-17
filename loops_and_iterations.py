"""
Python Tutorial for Beginners 7: Loops and Iterations - For/While Loops
Source: https://youtu.be/6iF8Xb7Z3wQ (Corey Schafer)
"""

# 1. Basic for Loop
nums = [1, 2, 3, 4, 5]
for num in nums:
    print(num)

# 2. break and continue
print("--- break at 3 ---")
for num in nums:
    if num == 3:
        print("Found!")
        break
    print(num)

print("--- continue at 3 ---")
for num in nums:
    if num == 3:
        print("Skipped 3")
        continue
    print(num)

# 3. Nested Loops
print("--- Nested Loops ---")
for num in [1, 2, 3]:
    for letter in "abc":
        print(num, letter)

# 4. range() Function
print("--- range(1, 11) ---")
for i in range(1, 11):
    print(i, end=" ")
print()

# 5. while Loop
print("--- while Loop ---")
x = 0
while x < 5:
    print(x)
    x += 1

# 6. while True with break
print("--- while True with break ---")
y = 0
while True:
    if y == 3:
        break
    print(y)
    y += 1
