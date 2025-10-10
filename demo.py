#!/usr/bin/env python3
"""
Demo script for Stage 1
"""

import subprocess
import os


def run_demo():
    """Run emulator demonstration"""

    test_commands = [
        "ls",
        "ls /home/user/documents",
        "cd /var/log",
        "cd",
        "unknown_command",
        "ls file1 file2 file3",
        "exit"
    ]

    print("=== Emulator Demonstration (Stage 1) ===")
    print()

    process = subprocess.Popen(
        ['python3', 'emulator.py'],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )

    input_commands = "\n".join(test_commands) + "\n"
    stdout, stderr = process.communicate(input=input_commands)

    print("Emulator output:")
    print(stdout)
    if stderr:
        print("Errors:")
        print(stderr)


def run_interactive_demo():
    """Run built-in demonstration"""
    print("=== Interactive Demo ===")
    os.system('python3 emulator.py demo')


if __name__ == "__main__":
    print("Choose demo type:")
    print("1 - Automatic demo")
    print("2 - Interactive demo")

    choice = input("Enter number (1 or 2): ").strip()

    if choice == "1":
        run_demo()
    else:
        run_interactive_demo()