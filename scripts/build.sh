#!/bin/bash
# Build script for Today CLI
# Usage: ./scripts/build.sh

set -e

echo "Building Today CLI..."

# Clean previous builds
rm -rf dist/ build/ *.egg-info

# Install build dependencies
pip install --upgrade pip setuptools wheel build

# Build package
python -m build

echo ""
echo "Build complete! Distribution files in dist/"
echo ""
echo "Install with: pip install dist/today_cli-*.whl"
echo "Or try: pip install -e ."
