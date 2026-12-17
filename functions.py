"""
Python Tutorial for Beginners 8: Functions
Source: https://youtu.be/9Os0o3wzS_I (Corey Schafer)
"""


# 1. Placeholder Function with pass
def placeholder_func():
    pass


# 2. Returning Values & Chaining Methods
def hello_func():
    return "Hello Function."


print(hello_func().upper())


# 3. Parameters & Default Arguments
def greet(greeting, name="You"):
    return f"{greeting}, {name}"


print(greet("Hi"))
print(greet("Hi", name="Corey"))


# 4. Arbitrary Positional (*args) and Keyword (**kwargs) Arguments
def student_info(*args, **kwargs):
    print("Positional (args):", args)
    print("Keyword (kwargs):", kwargs)


student_info("Math", "Art", name="John", age=22)

courses = ["Math", "Art"]
info = {"name": "John", "age": 22}
student_info(*courses, **info)  # unpacking list & dict


# 5. Practical Example: Leap Year & Days in Month
month_days = [0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


def is_leap(year):
    """Return True for leap years, False for non-leap years."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def days_in_month(year, month):
    """Return number of days in that month in that year."""
    if not 1 <= month <= 12:
        return "Invalid Month"
    if month == 2 and is_leap(year):
        return 29
    return month_days[month]


print("2017 Feb:", days_in_month(2017, 2))
print("2020 Feb:", days_in_month(2020, 2))
print("2017 May:", days_in_month(2017, 5))
