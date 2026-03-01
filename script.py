#!/usr/bin/env python3

import os
import sys

# Picture extensions (must be a tuple to work with 'endswith')
EXTENSIONS = (".png", ".jpg", ".jpeg")

def get_pictures(files):
    """
    Get only files with file extensions allowed

    Args:
        files (list): content of the current directory

    Returns:
        list: a list containing only the images
    """
    return [file for file in files if file.endswith(EXTENSIONS)]

def rename(original_dir, new_dir):
    """
    Rename files comparing directory content
    before and after removing the pictures

    Args:
        original_dir (list): dir content before removing pictures
        new_dir (list): dir content after removing pictures

    """

    for i in range(len(new_dir)):
        new_number = new_dir[i]
        original_number = original_dir[i]

        if new_number != original_number:
            target_name = f"{original_number[:4]}{new_number[4:]}"
            os.rename(new_number, target_name)

#########################
#                       #
#   MAIN ENTRY POINT    #
#                       #
#########################
if __name__ == "__main__":

    # Arguments passed to the script
    args = sys.argv[1:]

    # Check if user has specified arguments
    if not args:
        print("Error: no files specified. Killing current process")
        print("Use case: './script.py <image1> <image2> ...'")
        sys.exit(1)

    # Get initial state
    # We use 'sorted()' to ensure the order matches after removing
    before_removing = get_pictures(sorted(os.listdir()))

    for file in args:
        # Check wether files end with the extension
        # required or is not a directory
        if not file.endswith(EXTENSIONS) or os.path.isdir(file):
            print(f"Sorry, {file} is not a picture")
            continue

        try:
            os.remove(file)
        except FileNotFoundError:
            print(f"Error: {file} doesn't exist")

    # Capture final state and execute renaming
    after_removing = get_pictures(sorted(os.listdir()))
    rename(before_removing, after_removing)
