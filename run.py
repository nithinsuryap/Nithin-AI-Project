#!/usr/bin/env python
"""
Nithin AI Assistant Launcher
Runs login GUI first, then starts the assistant after successful login.
"""

import sys
import os
import subprocess

# Change to the script's directory
os.chdir(os.path.dirname(os.path.abspath(__file__)))

# Run login.py
print("Starting Nithin AI Assistant Launcher...")
print("=" * 50)
print("Step 1: Opening Login Window...")
print("=" * 50)

try:
    # Run login.py which will start the assistant after successful login
    subprocess.run([sys.executable, "login.py"], check=False)
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)

print("=" * 50)
print("Nithin AI Assistant Closed")
print("=" * 50)
