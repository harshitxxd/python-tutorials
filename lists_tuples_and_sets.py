"""
Python Tutorial for Beginners 4: Lists, Tuples, and Sets
Source: https://youtu.be/W8KRzm-HUcc (Corey Schafer)
"""

# 1. Lists: Creating, Indexing, and Slicing
courses = ["History", "Math", "Physics", "CompSci"]
print("Courses:", courses)
print("Length:", len(courses))
print("First:", courses[0])
print("Last (negative index):", courses[-1])
print("Slice [0:2]:", courses[0:2])
print("Slice [2:]:", courses[2:])

# 2. Modifying Lists
courses.append("Art")
courses.insert(0, "English")
courses_2 = ["Design", "Education"]
courses.extend(courses_2)
courses.remove("Math")
popped = courses.pop()
print("Popped:", popped)
print("Modified courses:", courses)

# 3. Sorting and Reversing
nums = [1, 5, 2, 4, 3]
sorted_nums = sorted(nums)  # returns new sorted list
print("Original nums:", nums)
print("sorted(nums):", sorted_nums)

nums.sort(reverse=True)     # sorts in place
print("nums.sort(reverse=True):", nums)
nums.reverse()
print("nums.reverse():", nums)

# 4. Numeric List Helpers
print("min:", min(nums), "max:", max(nums), "sum:", sum(nums))

# 5. Searching, Membership, and Looping
print("Index of 'Physics':", courses.index("Physics"))
print("'CompSci' in courses:", "CompSci" in courses)

for index, course in enumerate(courses, start=1):
    print(f"{index}. {course}")

# 6. List <-> String Conversion (join & split)
course_str = ", ".join(courses)
print("Joined:", course_str)
print("Split back:", course_str.split(", "))

# 7. Tuples (Immutable)
list_1 = ["History", "Math", "Physics", "CompSci"]
list_2 = list_1
list_1[0] = "Art"  # mutates both references
print("Mutable list_2:", list_2)

tuple_1 = ("History", "Math", "Physics", "CompSci")
tuple_2 = tuple_1
# tuple_1[0] = "Art"  # TypeError: 'tuple' object does not support item assignment
print("Immutable tuple_1:", tuple_1)
print("Immutable tuple_2:", tuple_2)

# 8. Sets (Unordered, Unique Values)
cs_courses = {"History", "Math", "Physics", "CompSci", "Math"}
art_courses = {"History", "Math", "Art", "Design"}
print("CS courses (unique):", cs_courses)
print("Intersection:", cs_courses.intersection(art_courses))
print("Difference (CS - Art):", cs_courses.difference(art_courses))
print("Union:", cs_courses.union(art_courses))

# Empty collections
empty_list = []
empty_tuple = ()
empty_set = set()  # {} creates an empty dict, not a set
print("Empty types:", type(empty_list), type(empty_tuple), type(empty_set))
