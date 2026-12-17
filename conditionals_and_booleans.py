"""
Python Tutorial for Beginners 6: Conditionals and Booleans - If, Else, and Elif Statements
Source: https://youtu.be/DZwmZ8Usvnk (Corey Schafer)
"""

# 1. Basic if, elif, and else Statements
language = "Java"

if language == "Python":
    print("Language is Python")
elif language == "Java":
    print("Language is Java")
elif language == "JavaScript":
    print("Language is JavaScript")
else:
    print("No match")

# 2. Logical Operators: and, or, not
user = "Admin"
logged_in = False

if user == "Admin" and logged_in:
    print("Admin Page")
else:
    print("Bad Creds")

if user == "Admin" or logged_in:
    print("Admin Page (or)")
else:
    print("Bad Creds")

if not logged_in:
    print("Please Log In")
else:
    print("Welcome")

# 3. Object Identity (is) vs Value Equality (==)
a = [1, 2, 3]
b = [1, 2, 3]
print("a == b:", a == b)
print("a is b:", a is b)
print("id(a):", id(a), "id(b):", id(b))

b = a
print("After b = a -> a is b:", a is b)

# 4. Truthy and Falsy Values
# False values: False, None, 0, 0.0, '', (), [], {}
for condition in [False, None, 0, "", [], {}, "Test", [1]]:
    if condition:
        print(repr(condition), "-> Evaluated to True")
    else:
        print(repr(condition), "-> Evaluated to False")
