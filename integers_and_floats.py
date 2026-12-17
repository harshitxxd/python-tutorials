"""
Python Tutorial for Beginners 3: Integers and Floats - Working with Numeric Data
Source: https://youtu.be/khKv-8q7YmY (Corey Schafer)
"""

# 1. Data Types: int and float
num_int = 3
num_float = 3.14
print("Type of 3:", type(num_int))
print("Type of 3.14:", type(num_float))

# 2. Arithmetic Operators
print("Addition (3 + 2):", 3 + 2)
print("Subtraction (3 - 2):", 3 - 2)
print("Multiplication (3 * 2):", 3 * 2)
print("Division (3 / 2):", 3 / 2)          # always returns float
print("Floor Division (3 // 2):", 3 // 2)  # drops decimal
print("Exponent (3 ** 2):", 3 ** 2)
print("Modulus (3 % 2):", 3 % 2)           # remainder

# 3. Order of Operations (PEMDAS)
print("3 * 2 + 1 =", 3 * 2 + 1)
print("3 * (2 + 1) =", 3 * (2 + 1))

# 4. Incrementing & Assignment Operators
num = 1
num = num + 1
print("After num + 1:", num)

num += 1
print("After += 1:", num)

num *= 10
print("After *= 10:", num)

# 5. Built-in Numeric Functions: abs() and round()
print("abs(-3):", abs(-3))
print("round(3.75):", round(3.75))
print("round(3.75, 1):", round(3.75, 1))

# 6. Comparison Operators (return bool)
num_1 = 3
num_2 = 2
print("3 == 2:", num_1 == num_2)
print("3 != 2:", num_1 != num_2)
print("3 > 2:", num_1 > num_2)
print("3 < 2:", num_1 < num_2)
print("3 >= 2:", num_1 >= num_2)
print("3 <= 2:", num_1 <= num_2)

# 7. Type Casting (String to int / float)
str_1 = "100"
str_2 = "200"
print("String concatenation:", str_1 + str_2)

cast_1 = int(str_1)
cast_2 = int(str_2)
print("After int() casting:", cast_1 + cast_2)
