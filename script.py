#!/usr/bin/env python3

import os
import sys

# Arguments passed to the script
args = sys.argv[1:]

# Picture extensions (must be a tuple to work with 'endswith')
extensions = (".png", ".jpg", ".jpeg")

def get_pictures(files):
    """
    Get only files with 'extensions' variable ending

    Args:
        files (list): content of the current directory

    Returns:
        list: a list containing only the images
    """
    return [file for file in files if file.endswith(extensions)]

# Check if user has specified arguments
if not args:
    print("Error: no files specified. Killing current process")
    print("Use case: './script.py <image1> <image2> ...'")
    sys.exit(1)
else:
    pictures = get_pictures(sorted(os.listdir()))
    for file in args:
        if not file.endswith(extensions) or os.path.isdir(file):
            print(f"Sorry, {file} is not a picture")
        else:
            os.system(f'rm {file}')
