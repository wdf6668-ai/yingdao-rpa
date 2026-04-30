#!/usr/bin/env python3
"""
ShadowBot (影刀) Workflow Finder
Searches for workflow UUIDs in local ShadowBot database.

Usage:
    python find_workflow.py --keyword "workflow_name"
    python find_workflow.py --list-all
"""

import argparse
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

        tasks_db = os.path.join(user_dir, 'tasks.db3')
        if os.path.exists(tasks_db):
            return tasks_db

    return None

def find_workflows(keyword=None, list_all=False):
    """Find workflows in ShadowBot database"""
    db_path = find_user_db_path()

    if not db_path:
        print("Error: Could not find ShadowBot user database")
        print("Make sure ShadowBot has been run at least once")
        return []

    print(f"Searching database: {db_path}")

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    if list_all:
        cursor.execute("SELECT uuid, name, ownerName, createTime, modifyTime FROM developmentsync_apps_v2 WHERE isRecycleBin = 0 ORDER BY name")
    elif keyword:
        cursor.execute(
            "SELECT uuid, name, ownerName, createTime, modifyTime FROM developmentsync_apps_v2 WHERE name LIKE ? AND isRecycleBin = 0 ORDER BY name",
            (f"%{keyword}%",)
        )
    else:
        print("Error: Please provide --keyword or --list-all")
        return []

    results = cursor.fetchall()
    conn.close()

    return results

def display_results(results):
    """Display search results"""
    if not results:
        print("No workflows found.")
        return

    print(f"\nFound {len(results)} workflow(s):\n")
    print(f"{'Name':<30} {'UUID':<38} {'Owner':<15} {'Created'}")
    print("-" * 100)

    for row in results:
        uuid, name, owner, create_time, modify_time = row
        name = name[:28] if name else ""
        owner = owner[:13] if owner else ""
        create_time = create_time[:10] if create_time else ""
        print(f"{name:<30} {uuid:<38} {owner:<15} {create_time}")

def main():
    parser = argparse.ArgumentParser(
        description="Find ShadowBot (影刀) workflow UUIDs in local database"
    )
    parser.add_argument(
        "--keyword", "-k",
        help="Search keyword to filter workflows by name"
    )
    parser.add_argument(
        "--list-all", "-a",
        action="store_true",
        help="List all workflows"
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output in JSON format"
    )

    args = parser.parse_args()

    results = find_workflows(args.keyword, args.list_all)

    if args.json:
        output = [
            {"uuid": r[0], "name": r[1], "owner": r[2], "created": r[3], "modified": r[4]}
            for r in results
        ]
        print(json.dumps(output, ensure_ascii=False, indent=2))
    else:
        display_results(results)

if __name__ == "__main__":
    main()