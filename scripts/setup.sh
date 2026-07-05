#!/bin/bash
set -euo pipefail
echo "Setting up CNAPP Agent..."
pip install -e ".[dev]"
echo "Setup complete!"
