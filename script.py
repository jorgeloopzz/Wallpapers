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

def rename(pictures, picture):
    """
    Rename next files in numbering order after removing a picture

    Args:
        pictures (list): list with images gotten via 'get_pictures' function
        picture (string): name of the image that's being removed

    """
    i = pictures.index(picture) + 1
    current_number = dict(name = picture[:4], type = picture[4:])
    os.system(f"rm {picture}")

    while i < len(pictures):
        next_number = dict(name = pictures[i][:4], type = pictures[i][4:])

        os.system(f"mv {next_number["name"]}{next_number["type"]} {current_number["name"]}{current_number["type"]}")

        current_number["name"] = next_number["name"]
        current_number["type"] = next_number["type"]
        i += 1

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
        pictures = get_pictures(sorted(os.listdir()))
        for file in args:
            if not file.endswith(extensions) or os.path.isdir(file):
                print(f"Sorry, {file} is not a picture")
            else:
                rename(pictures, file)
