#!/bin/bash

# If a command fails then the deploy stops
set -e

echo "Review with a local run og Hugo...\n"

# Remove macOS "._" metadata files, which Hugo tries to read as config or content
find config content layouts themes/blowfish -name '._*' -type f -delete

# Build the project and serve locally
hugo server -D # if using a theme, replace with `hugo -t <YOURTHEME>`

