#!/usr/bin/env python3
"""
ShadowBot (影刀) Workflow Launcher
Launches a ShadowBot workflow by its UUID.

Usage:
    python run_workflow.py --uuid <workflow-uuid>
    python run_workflow.py --uuid <workflow-uuid> --name <workflow-name>
"""

import argparse
import subprocess
import sys
import os

SHADOWBOT_PATHS = [
    r"C:\Program Files\ShadowBot\ShadowBot.exe",
    r"C:\Program Files (x86)\ShadowBot\ShadowBot.exe",
    os.path.expanduser(r"~\AppData\Local\ShadowBot\ShadowBot.exe"),
]

def find_shadowbot_path():
    """Find ShadowBot executable path"""
    for path in SHADOWBOT_PATHS:
        if os.path.exists(path):
            return path
    return SHADOWBOT_PATHS[0]

def launch_workflow(uuid, name=None):
    """Launch ShadowBot workflow by UUID"""
    shadowbot_path = find_shadowbot_path()

    if not os.path.exists(shadowbot_path):
        print(f"Error: ShadowBot not found at {shadowbot_path}")
        print("Please install ShadowBot or update SHADOWBOT_PATH in this script")
        return False

    cmd = f'"{shadowbot_path}" "shadowbot:Run?robot-uuid={uuid}"'

    print(f"Launching ShadowBot workflow...")
    print(f"UUID: {uuid}")
    if name:
        print(f"Name: {name}")
    print(f"Command: {cmd}")

    try:
        subprocess.Popen(cmd, shell=True)
        print("Workflow launched successfully!")
        return True
    except Exception as e:
        print(f"Error launching workflow: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(
        description="Launch ShadowBot (影刀) workflow by UUID"
    )
    parser.add_argument(
        "--uuid", "-u",
        required=True,
        help="Workflow UUID (e.g., 3cb279e3-012f-4473-a58f-68a0cd7587d9)"
    )
    parser.add_argument(
        "--name", "-n",
        help="Workflow name (optional, for display only)"
    )

    args = parser.parse_args()

    success = launch_workflow(args.uuid, args.name)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()