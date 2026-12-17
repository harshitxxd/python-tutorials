"""
Python Tutorial: File Objects - Reading and Writing to Files
Source: https://youtu.be/Uh2ebFW8OYM (Corey Schafer)
"""

import os
import tempfile

with tempfile.TemporaryDirectory() as tmp_dir:
    test_file = os.path.join(tmp_dir, "test.txt")
    copy_file = os.path.join(tmp_dir, "test_copy.txt")
    bin_src = os.path.join(tmp_dir, "sample.bin")
    bin_dst = os.path.join(tmp_dir, "sample_copy.bin")

    # 1. Writing to a File with Context Manager ('w')
    with open(test_file, "w", encoding="utf-8") as f:
        f.write("1) This is a test file.\n")
        f.write("2) With multiple lines of data...\n")
        f.write("3) Third line\n")
        f.write("4) Fourth line\n")

    # 2. Manual open/close & File Attributes
    f = open(test_file, "r", encoding="utf-8")
    print("File name:", os.path.basename(f.name))
    print("File mode:", f.mode)
    f.close()
    print("Closed after f.close():", f.closed)

    # 3. Reading with Context Manager: read(), readlines(), readline(), iteration
    with open(test_file, "r", encoding="utf-8") as f:
        print("\n--- f.read() ---")
        print(f.read(), end="")
    print("Closed after with-block:", f.closed)

    with open(test_file, "r", encoding="utf-8") as f:
        print("\n--- Iterating line by line ---")
        for line in f:
            print(line, end="")

    # 4. Reading in Chunks + f.tell() & f.seek()
    with open(test_file, "r", encoding="utf-8") as f:
        size_to_read = 10
        f_contents = f.read(size_to_read)
        print("\n--- First chunk & tell/seek ---")
        print("Chunk 1:", repr(f_contents))
        print("Position (tell):", f.tell())
        f.seek(0)
        print("Position after seek(0):", f.tell())

        print("All chunks:")
        chunk = f.read(size_to_read)
        while len(chunk) > 0:
            print(chunk, end="*")
            chunk = f.read(size_to_read)
        print()

    # 5. Copying a Text File
    with open(test_file, "r", encoding="utf-8") as rf:
        with open(copy_file, "w", encoding="utf-8") as wf:
            for line in rf:
                wf.write(line)

    # 6. Copying a Binary File in Chunks ('rb' / 'wb')
    with open(bin_src, "wb") as bf:
        bf.write(bytes(range(256)) * 20)

    chunk_size = 4096
    with open(bin_src, "rb") as rf:
        with open(bin_dst, "wb") as wf:
            rf_chunk = rf.read(chunk_size)
            while len(rf_chunk) > 0:
                wf.write(rf_chunk)
                rf_chunk = rf.read(chunk_size)

    print("\nText copy size:", os.path.getsize(copy_file), "bytes")
    print("Binary copy size:", os.path.getsize(bin_dst), "bytes")
