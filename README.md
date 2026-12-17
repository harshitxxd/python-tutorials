# Python Tutorials

Beginner-friendly Python examples covering core language features, collections, functions, files, modules, and operating-system utilities. Each tutorial is a standalone script, except `modules_and_stdlib.py`, which also imports the local helper module `my_module.py`.

## Getting started

Use Python 3.6 or newer. From this directory, run an example with:

```powershell
python strings.py
```

Replace `strings.py` with the script you want to explore. Some examples print values as they run; the file and OS examples use temporary directories and clean them up automatically.

Several examples follow Corey Schafer's beginner Python videos; source links and attribution are recorded in the corresponding scripts.

## Tutorial index

The index is generated from each script's module docstring and numbered topic comments. When adding or changing tutorials, keep those descriptions and topic headings current. GitHub Actions regenerates and commits this section when Python files are pushed.

<!-- BEGIN GENERATED TUTORIAL INDEX -->

| File | Description | Topics |
| --- | --- | --- |
| `conditionals_and_booleans.py` | Python Tutorial for Beginners 6: Conditionals and Booleans - If, Else, and Elif Statements | Basic if, elif, and else Statements, Logical Operators: and, or, not, Object Identity (is) vs Value Equality (==), Truthy and Falsy Values |
| `dictionaries.py` | Python Tutorial for Beginners 5: Dictionaries - Working with Key-Value Pairs | Creating a Dictionary, Accessing Values ([] vs .get()), Adding and Updating Values, Removing Values (del and .pop()), Length, Keys, Values, Items, Looping Through a Dictionary |
| `file_objects.py` | Python Tutorial: File Objects - Reading and Writing to Files | Writing to a File with Context Manager ('w'), Manual open/close & File Attributes, Reading with Context Manager: read(), readlines(), readline(), iteration, Reading in Chunks + f.tell() & f.seek(), Copying a Text File, Copying a Binary File in Chunks ('rb' / 'wb') |
| `functions.py` | Python Tutorial for Beginners 8: Functions | Placeholder Function with pass, Returning Values & Chaining Methods, Parameters & Default Arguments, Arbitrary Positional (*args) and Keyword (**kwargs) Arguments, Practical Example: Leap Year & Days in Month |
| `integers_and_floats.py` | Python Tutorial for Beginners 3: Integers and Floats - Working with Numeric Data | Data Types: int and float, Arithmetic Operators, Order of Operations (PEMDAS), Incrementing & Assignment Operators, Built-in Numeric Functions: abs() and round(), Comparison Operators (return bool), Type Casting (String to int / float) |
| `lists_tuples_and_sets.py` | Python Tutorial for Beginners 4: Lists, Tuples, and Sets | Lists: Creating, Indexing, and Slicing, Modifying Lists, Sorting and Reversing, Numeric List Helpers, Searching, Membership, and Looping, List <-> String Conversion (join & split), Tuples (Immutable), Sets (Unordered, Unique Values) |
| `loops_and_iterations.py` | Python Tutorial for Beginners 7: Loops and Iterations - For/While Loops | Basic for Loop, break and continue, Nested Loops, range() Function, while Loop, while True with break |
| `modules_and_stdlib.py` | Python Tutorial for Beginners 9: Import Modules and Exploring The Standard Library | Importing a Custom Module (different import styles), Module Search Path (sys.path), Standard Library Examples |
| `my_module.py` | Custom module used in modules_and_stdlib.py (Corey Schafer Tutorial 9). | Supporting module |
| `os_module.py` | Python Tutorial: OS Module - Use Underlying Operating System Functionality | Exploring attributes & methods in os, Inspecting Current Working Directory & Listing Files, Directory Creation, Renaming, Stat, Walk & Cleanup (in a safe temp dir), Environment Variables, os.path Utilities |
| `strings.py` | Python Tutorial for Beginners 2: Strings - Working with Textual Data | Basic String Assignment and Printing, Handling Quotes Inside Strings, Multi-line Strings (Triple Quotes), String Length, Accessing Characters (Indexing), String Slicing [start:end] (start inclusive, end exclusive), Common String Methods, String Concatenation, String Formatting, Exploring String Methods (dir & help) |

<!-- END GENERATED TUTORIAL INDEX -->
