#!/bin/bash

# Navigate to the script's directory if called from elsewhere
cd "$(dirname "$0")"

echo "==================================="
echo "Starting the Profanity Engine Demo!"
echo "==================================="f

# Run the demo using python3 as python is not aliased by default on macOS
python3 demo.py
