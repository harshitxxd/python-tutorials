"""
Python Tutorial for Beginners 2: Strings - Working with Textual Data
Source: https://youtu.be/k9TUPpGqYTo (Corey Schafer)
"""

# 1. Basic String Assignment and Printing
message = "Hello World"
print(message)

# 2. Handling Quotes Inside Strings
# Escaping single quote with backslash:
escaped_message = 'Bobby\'s World'
print(escaped_message)

# Using double quotes around a string with an apostrophe:
double_quote_message = "Bobby's World"
print(double_quote_message)

# 3. Multi-line Strings (Triple Quotes)
multiline_message = """Bobby's World was a good
cartoon in the 1990s."""
print(multiline_message)

# 4. String Length
print("Length:", len(message))

# 5. Accessing Characters (Indexing)
print("First character:", message[0])
print("Character at index 6:", message[6])

# 6. String Slicing [start:end] (start inclusive, end exclusive)
print("First 5 chars:", message[0:5])
print("Shorthand [:5]:", message[:5])
print("From index 6 to end:", message[6:])

# 7. Common String Methods
print("Lowercase:", message.lower())
print("Uppercase:", message.upper())
print("Count 'Hello':", message.count("Hello"))
print("Count 'l':", message.count("l"))
print("Find 'World':", message.find("World"))
print("Find 'Universe':", message.find("Universe"))  # -1 if not found

# replace() returns a new string; it does not mutate the original
new_message = message.replace("World", "Universe")
print("Original:", message)
print("Replaced:", new_message)

# 8. String Concatenation
greeting = "Hello"
name = "Michael"
concat_message = greeting + ", " + name + ". Welcome!"
print(concat_message)

# 9. String Formatting
# .format() method
formatted_message = "{}, {}. Welcome!".format(greeting, name)
print(formatted_message)

# f-strings (Python 3.6+)
f_message = f"{greeting}, {name}. Welcome!"
print(f_message)

# Expressions / methods inside f-strings
f_upper_message = f"{greeting}, {name.upper()}. Welcome!"
print(f_upper_message)

# 10. Exploring String Methods (dir & help)
# Uncomment to inspect available attributes/methods and documentation:
# print(dir(message))
# print(help(str))
# print(help(str.lower))
