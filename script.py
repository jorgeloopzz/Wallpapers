#!/usr/bin/env python3

import os

# Directory content sorted
files = sorted(os.listdir())

# Picture extensions
extensions = (".png", ".jpg", ".jpeg")

for file in files:
    if file.endswith(extensions):
        print(file)

