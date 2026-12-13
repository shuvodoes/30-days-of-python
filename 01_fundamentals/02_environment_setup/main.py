"""
Lesson 02: Environment Setup

This lesson is theory only. Watch the video for the full walkthrough.
Run this file to confirm that Python is installed and working correctly.
"""

# --- Quick Summary ---
# 1. Download Python from python.org and install it.
#    (On Windows, tick "Add Python to PATH" during installation.)
# 2. Install a code editor such as VS Code.
# 3. Create a project folder and open it in the editor.
# 4. Create a file ending in .py and run it from the terminal:
#       python main.py

# --- Setup Check ---
import platform
import sys

print("Setup check")
print("-----------")
print(f"Python version : {platform.python_version()}")
print(f"Operating system: {platform.system()}")
print(f"Python location : {sys.executable}")

if sys.version_info >= (3, 12):
    print("\nYou're all set. Python is ready to go!")
else:
    print("\nYour Python is older than 3.12. Please update it to follow along.")