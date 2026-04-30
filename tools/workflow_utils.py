#!/usr/bin/env python3
"""
ShadowBot (影刀) Workflow Utilities
Shared utilities for ShadowBot workflow management.
"""

import sqlite3
import os
import glob
from typing import List, Tuple, Optional

SHADOWBOT_PATHS = [
    r"C:\Program Files\ShadowBot\ShadowBot.exe",
    r"C:\Program Files (x86)\ShadowBot\ShadowBot.exe",
]

DEFAULT_SHADOWBOT_PATH = r"C:\Program Files\ShadowBot\ShadowBot.exe"

def get_shadowbot_path() -> str:
    """Get ShadowBot executable path"""
    for path in SHADOWBOT_PATHS:
        if os.path.exists(path):
            return path
    return DEFAULT_SHADOWBOT_PATH

def find_user_db_path() -> Optional[str]:
    """Find ShadowBot user database path"""
    local_appdata = os.environ.get('LOCALAPPDATA', '')
    shadowbot_path = os.path.join(local_appdata, 'ShadowBot', 'users')

    if not os.path.exists(shadowbot_path):
        return None

    user_dirs = glob.glob(os.path.join(shadowbot_path, '*'))

    for user_dir in user_dirs:
        db_path = os.path.join(user_dir, 'user.db3')
        if os.path.exists(db_path):
            return db_path

    return None

def get_all_workflows() -> List[Tuple]:
    """Get all workflows from database"""
    db_path = find_user_db_path()
    if not db_path:
        return []

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT uuid, name, ownerName, createTime, modifyTime
        FROM developmentsync_apps_v2
        WHERE isRecycleBin = 0
        ORDER BY name
    """)

    results = cursor.fetchall()
    conn.close()

    return results

def find_workflow_by_name(name: str) -> Optional[Tuple]:
    """Find workflow UUID by name"""
    db_path = find_user_db_path()
    if not db_path:
        return None

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT uuid, name FROM developmentsync_apps_v2 WHERE name = ? AND isRecycleBin = 0",
        (name,)
    )

    result = cursor.fetchone()
    conn.close()

    return result

def search_workflows(keyword: str) -> List[Tuple]:
    """Search workflows by keyword"""
    db_path = find_user_db_path()
    if not db_path:
        return []

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT uuid, name, ownerName FROM developmentsync_apps_v2 WHERE name LIKE ? AND isRecycleBin = 0",
        (f"%{keyword}%",)
    )

    results = cursor.fetchall()
    conn.close()

    return results

def build_launch_command(uuid: str) -> str:
    """Build ShadowBot launch command for a workflow"""
    path = get_shadowbot_path()
    return f'"{path}" "shadowbot:Run?robot-uuid={uuid}"'

def launch_workflow(uuid: str, name: str = None) -> bool:
    """Launch ShadowBot workflow by UUID"""
    import subprocess

    shadowbot_path = get_shadowbot_path()

    if not os.path.exists(shadowbot_path):
        print(f"Error: ShadowBot not found at {shadowbot_path}")
        return False

    cmd = build_launch_command(uuid)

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