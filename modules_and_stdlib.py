"""
Python Tutorial for Beginners 9: Import Modules and Exploring The Standard Library
Source: https://youtu.be/CqvZ3vGoGs0 (Corey Schafer)
"""

import calendar
import datetime
import math
import os
import random
import sys

# 1. Importing a Custom Module (different import styles)
import my_module
import my_module as mm
from my_module import find_index, test

courses = ["History", "Math", "Physics", "CompSci"]
print("Index via my_module:", my_module.find_index(courses, "Math"))
print("Index via alias mm:", mm.find_index(courses, "Physics"))
print("Index via direct import:", find_index(courses, "CompSci"))
print("Imported variable 'test':", test)

# 2. Module Search Path (sys.path)
print("sys.path[0] (current script dir):", sys.path[0])

# 3. Standard Library Examples
print("Random choice:", random.choice(courses))
print("sin(90 deg):", math.sin(math.radians(90)))
print("Today:", datetime.date.today())
print("Is 2020 leap year?", calendar.isleap(2020))
print("Current working dir:", os.getcwd())
print("os module file:", os.__file__)
