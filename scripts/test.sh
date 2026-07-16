#!/bin/bash
# Test script for Today CLI
# Usage: ./scripts/test.sh

set -e

echo "Running Today CLI tests..."

# Install test dependencies
pip install pytest pytest-cov

# Run tests with coverage
python -m pytest today/tests/ \
    --verbose \
    --cov=today \
    --cov-report=term-missing \
    --cov-report=html:coverage/

echo ""
echo "Tests complete! Coverage report in coverage/"
