---
name: "yingdao-rpa"
description: "Control ShadowBot (影刀) RPA workflow execution. Invoke when user asks to launch, stop, or manage ShadowBot RPA workflows, or to find workflow UUIDs in local database."
---

# ShadowBot (影刀) RPA Controller

A skill for controlling ShadowBot (影刀) RPA workflows via command-line interface.

## Overview

ShadowBot (影刀) is a Windows RPA tool that can be controlled via command-line arguments. This skill provides utilities to:
- Launch ShadowBot workflows by UUID
- Find workflow UUIDs in local SQLite database
- Manage workflow execution programmatically

## Core Components

### 1. Workflow Launcher (`run_workflow.py`)

Launches a ShadowBot workflow by its UUID.

```python
import subprocess

SHADOWBOT_PATH = r"C:\Program Files\ShadowBot\ShadowBot.exe"
WORKFLOW_UUID = "your-workflow-uuid-here"

def launch_workflow():
    cmd = f'"{SHADOWBOT_PATH}" "shadowbot:Run?robot-uuid={WORKFLOW_UUID}"'
    subprocess.Popen(cmd, shell=True)
```

### 2. Workflow Finder (`find_workflow.py`)

Automatically finds ShadowBot workflow UUIDs from local database.

**Database Location:**
```
C:\Users\{username}\AppData\Local\ShadowBot\users\{user_id}\user.db3
```

**Key Tables:**
- `development_apps` - Contains `uuid` and `name` columns
- `tasks` - Contains task execution history

**Search Script:**
```python
import sqlite3

db_path = r"C:\Users\{username}\AppData\Local\ShadowBot\users\{user_id}\user.db3"
keyword = "workflow_name"

conn = sqlite3.connect(db_path)
cursor = conn.cursor()
cursor.execute("SELECT uuid, name FROM development_apps WHERE name LIKE ?", (f"%{keyword}%",))
results = cursor.fetchall()
# Returns: [(uuid, name), ...]
```

## Usage

### Launch a Known Workflow

```bash
# Via command line
"C:\Program Files\ShadowBot\ShadowBot.exe" "shadowbot:Run?robot-uuid=YOUR-UUID-HERE"

# Via Python
python tools/run_workflow.py --uuid "YOUR-UUID-HERE"
```

### Find Workflow UUID

```bash
python tools/find_workflow.py --keyword "workflow_name"
```

### List All Workflows

```bash
python tools/list_workflows.py
```

## File Structure

```
yingdao-rpa/
├── SKILL.md
├── README.md
└── tools/
    ├── run_workflow.py      # Launch workflow by UUID
    ├── find_workflow.py     # Search workflows in database
    ├── list_workflows.py    # List all local workflows
    └── workflow_utils.py    # Shared utilities
```

## Requirements

- ShadowBot (影刀) installed at `C:\Program Files\ShadowBot\ShadowBot.exe`
- Python 3.7+
- SQLite3 (built into Python)

## Database Schema

### development_apps Table
| Column | Type | Description |
|--------|------|-------------|
| uuid | TEXT | Unique workflow identifier |
| name | TEXT | Workflow display name |
| ownerName | TEXT | Creator name |
| createTime | TEXT | Creation timestamp |
| modifyTime | TEXT | Last modification time |

### tasks Table
| Column | Type | Description |
|--------|------|-------------|
| uuid | TEXT | Task UUID |
| appId | TEXT | Associated workflow UUID |
| appName | TEXT | Workflow name |
| status | INTEGER | Execution status |
| createTime | TEXT | Execution timestamp |

## Notes

- Workflow UUIDs are stored locally in SQLite database
- The `shadowbot:Run?robot-uuid=` protocol is ShadowBot's URL scheme for launching workflows
- Community version supports command-line launching
- Enterprise version supports additional API-based launching