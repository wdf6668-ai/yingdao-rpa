#!/usr/bin/env python3
"""
ShadowBot (影刀) Workflow List
Lists all local ShadowBot workflows with their UUIDs.

Usage:
    python list_workflows.py
"""

import sqlite3
import os
import glob
import json

def find_user_db_path():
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

def get_all_workflows():
    """Get all workflows from ShadowBot database"""
    db_path = find_user_db_path()

    if not db_path:
        print("Error: Could not find ShadowBot user database")
        print("Make sure ShadowBot has been run at least once")
        return []

    print(f"Database: {db_path}\n")

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT uuid, name, ownerName, createTime, modifyTime, description
        FROM developmentsync_apps_v2
        WHERE isRecycleBin = 0
        ORDER BY name
    """)

    results = cursor.fetchall()
    conn.close()

    return results

def display_workflows(workflows):
    """Display workflows in table format"""
    if not workflows:
        print("No workflows found.")
        return

    print(f"{'Name':<35} {'UUID':<38} {'Owner':<15} {'Modified'}")
    print("=" * 110)

    for row in workflows:
        uuid, name, owner, create_time, modify_time, desc = row
        name = (name[:33] + "..") if name and len(name) > 35 else (name or "")
        owner = (owner[:13] + "..") if owner and len(owner) > 15 else (owner or "")
        modify_time = modify_time[:10] if modify_time else ""

        print(f"{name:<35} {uuid:<38} {owner:<15} {modify_time}")

    print(f"\nTotal: {len(workflows)} workflow(s)")

def export_to_json(workflows, filename="workflows.json"):
    """Export workflows to JSON file"""
    data = []
    for row in workflows:
        uuid, name, owner, create_time, modify_time, desc = row
        data.append({
            "uuid": uuid,
            "name": name,
            "owner": owner,
            "created": create_time,
            "modified": modify_time,
            "description": desc
        })

    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print(f"\nExported to {filename}")

def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="List all ShadowBot (影刀) workflows with UUIDs"
    )
    parser.add_argument(
        "--json", "-j",
        action="store_true",
        help="Export to JSON format"
    )
    parser.add_argument(
        "--output", "-o",
        help="Output file path (for JSON export)"
    )

    args = parser.parse_args()

    workflows = get_all_workflows()

    if args.json:
        filename = args.output or "shadowbot_workflows.json"
        export_to_json(workflows, filename)
    else:
        display_workflows(workflows)

if __name__ == "__main__":
    main()