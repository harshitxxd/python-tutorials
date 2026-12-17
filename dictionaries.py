"""
Python Tutorial for Beginners 5: Dictionaries - Working with Key-Value Pairs
Source: https://youtu.be/daefaLgNkw0 (Corey Schafer)
"""

# 1. Creating a Dictionary
student = {"name": "John", "age": 25, "courses": ["Math", "CompSci"]}
print("Student:", student)

# 2. Accessing Values ([] vs .get())
print("Name:", student["name"])
print("Courses:", student["courses"])
# student["phone"]  # raises KeyError if key does not exist
print("Phone (.get):", student.get("phone"))
print("Phone (.get with default):", student.get("phone", "Not Found"))

# 3. Adding and Updating Values
student["phone"] = "555-5555"
student["name"] = "Jane"
print("After add/update:", student)

student.update({"name": "John", "age": 26, "phone": "111-1111"})
print("After .update():", student)

# 4. Removing Values (del and .pop())
del student["age"]
print("After del 'age':", student)

removed_phone = student.pop("phone")
print("Popped phone:", removed_phone)
print("After .pop('phone'):", student)

# 5. Length, Keys, Values, Items
print("Length:", len(student))
print("Keys:", student.keys())
print("Values:", student.values())
print("Items:", student.items())

# 6. Looping Through a Dictionary
print("Looping keys:")
for key in student:
    print(" ", key)

print("Looping key-value pairs:")
for key, value in student.items():
    print(f"  {key}: {value}")
