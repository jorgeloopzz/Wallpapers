#!/usr/bin/env python3

import os
import sys

# Directory content sorted
files = sorted(os.listdir())

# Arguments passed to the script
args = sys.argv[1:]

# Picture extensions (must be a tuple to work with 'endswith')
extensions = (".png", ".jpg", ".jpeg")

# Check if user has specified arguments
if not args:
    print("Error: no files specified. Killing current process")
    print("Use case: './script.py <image1> <image2> ...'")
    sys.exit(1)
else:
    for file in args:
        if not file.endswith(extensions) or os.path.isdir(file):
            print(f"Sorry, {file} is not a picture")
        else:
            print(f"{file} is a picture")
