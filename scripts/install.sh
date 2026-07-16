#!/bin/bash
# Installation script for Today CLI
# Usage: ./scripts/install.sh

set -e

echo "Installing Today CLI..."

# Check Python version
python_version=$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
required="3.8"

if [ "$(printf '%s\n' "$required" "$python_version" | sort -V | head -n1)" != "$required" ]; then
    echo "Error: Python $required+ required (found $python_version)"
    exit 1
fi

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

# Install package in development mode
echo "Installing package..."
pip install -e .

echo ""
echo "Installation complete!"
echo ""
echo "Run: today --help"
