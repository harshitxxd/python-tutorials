"""
Python Tutorial: OS Module - Use Underlying Operating System Functionality
Source: https://youtu.be/tJxcKyFMTGo (Corey Schafer)
"""

from datetime import datetime
import os
import tempfile

# 0. Exploring attributes & methods in os
print("dir(os) count:", len(dir(os)))  # print(dir(os)) to see all attributes/methods

# 1. Inspecting Current Working Directory & Listing Files
original_cwd = os.getcwd()
print("Current Working Dir:", original_cwd)
print("Entries in CWD (first 5):", os.listdir()[:5])

# 2. Directory Creation, Renaming, Stat, Walk & Cleanup (in a safe temp dir)
with tempfile.TemporaryDirectory() as tmp_dir:
    os.chdir(tmp_dir)

    # mkdir (single level) vs makedirs (nested levels)
    os.mkdir("single_dir")
    os.makedirs("nested_dir/sub_dir")

    # Create and rename a file
    with open("test.txt", "w", encoding="utf-8") as f:
        f.write("Hello OS module!\n")
    os.rename("test.txt", "demo.txt")

    # File metadata via os.stat()
    info = os.stat("demo.txt")
    mod_time = datetime.fromtimestamp(info.st_mtime)
    print("demo.txt size (bytes):", info.st_size)
    print("demo.txt modified:", mod_time)

    # Walk directory tree via os.walk()
    print("os.walk() output:")
    for dirpath, dirnames, filenames in os.walk(tmp_dir):
        print("  Path:", dirpath)
        print("  Dirs:", dirnames)
        print("  Files:", filenames)

    # Remove directories (rmdir / removedirs)
    os.rmdir("single_dir")
    os.removedirs("nested_dir/sub_dir")

    os.chdir(original_cwd)

# 3. Environment Variables
home_dir = os.environ.get("USERPROFILE") or os.environ.get("HOME")
print("Home directory from env:", home_dir)

# 4. os.path Utilities
sample_path = os.path.join(original_cwd, "python-tutorials", "os_module.py")
print("Joined path:", sample_path)
print("Basename:", os.path.basename(sample_path))
print("Dirname:", os.path.dirname(sample_path))
print("Split (dir, file):", os.path.split(sample_path))
print("Splitext (root, ext):", os.path.splitext(sample_path))
print("Exists:", os.path.exists(sample_path))
print("Is file:", os.path.isfile(sample_path))
print("Is dir:", os.path.isdir(sample_path))
print("dir(os.path) count:", len(dir(os.path)))  # print(dir(os.path)) for all path methods
