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
            os.system(f"mv {new_number} {original_number[:4]}{new_number[4:]}")

#########################
#                       #
#   MAIN ENTRY POINT    #
#                       #
#########################
if __name__ == "__main__":
    # Check if user has specified arguments
    if not args:
        print("Error: no files specified. Killing current process")
        print("Use case: './script.py <image1> <image2> ...'")
        sys.exit(1)
    else:
        before_removing = get_pictures(sorted(os.listdir()))
        for file in args:
            if not file.endswith(extensions) or os.path.isdir(file):
                print(f"Sorry, {file} is not a picture")
            else:
                os.system(f"rm {file}")
        after_removing = get_pictures(sorted(os.listdir()))
        rename(before_removing, after_removing)
