#!/bin/bash
# Setup script for sandbox jail directory
# This script must be run with sudo

echo "Setting up sandbox jail directory..."

SANDBOX_ROOT="$HOME/sandbox_project/sandbox_root"

# Copy required binaries
echo "Copying python3..."
cp /usr/bin/python3.12 "$SANDBOX_ROOT/python3" 2>/dev/null || cp /usr/bin/python3 "$SANDBOX_ROOT/python3"

echo "Copying bash..."
cp /bin/bash "$SANDBOX_ROOT/" 2>/dev/null

# Copy test script
echo "Copying test_script.py..."
cp "$HOME/sandbox_project/test_script.py" "$SANDBOX_ROOT/"

# Make binaries executable
chmod +x "$SANDBOX_ROOT/python3" 2>/dev/null
chmod +x "$SANDBOX_ROOT/bash" 2>/dev/null

echo "✅ Jail setup complete!"
echo "Contents of sandbox_root:"
ls -la "$SANDBOX_ROOT"
