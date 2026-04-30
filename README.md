# ShadowBot (影刀) RPA Controller

A skill for controlling ShadowBot (影刀) RPA workflows via command-line interface.

## Overview

ShadowBot (影刀) is a Windows RPA tool that can be controlled via command-line arguments. This skill enables AI assistants to:

- Launch ShadowBot workflows by UUID
- Find workflow UUIDs in local SQLite database
- List all available workflows
- Manage workflow execution programmatically

## Quick Start

### 1. List All Workflows

```bash
python tools/list_workflows.py
```

Output:
```
Name                                UUID                                  Owner           Modified
======================================================================================================
日常工作                             3cb279e3-012f-4473-a58f-68a0cd7587d9  阳光6668        2026-02-12

Total: 1 workflow(s)
```

### 2. Find Workflow UUID

```bash
# Search by keyword
python tools/find_workflow.py --keyword "日常"

# List all workflows
python tools/find_workflow.py --list-all
```

### 3. Launch a Workflow

```bash
python tools/run_workflow.py --uuid "3cb279e3-012f-4473-a58f-68a0cd7587d9" --name "日常工作"
```

## File Structure

```
yingdao-rpa/
├── SKILL.md                 # Skill definition for Trae AI
├── README.md                # This file
└── tools/
    ├── run_workflow.py      # Launch workflow by UUID
    ├── find_workflow.py     # Search workflows in database
    ├── list_workflows.py    # List all local workflows
    └── workflow_utils.py    # Shared utilities
```

## How It Works

### Command-Line Launch

ShadowBot supports URL protocol launching:

```cmd
"C:\Program Files\ShadowBot\ShadowBot.exe" "shadowbot:Run?robot-uuid={UUID}"
```

### Database Location

Workflow UUIDs are stored in local SQLite database:

```
C:\Users\{username}\AppData\Local\ShadowBot\users\{user_id}\user.db3
```

### Key Tables

**development_apps** - Contains workflow definitions:
| Column | Description |
|--------|-------------|
| uuid | Unique workflow identifier |
| name | Display name |
| ownerName | Creator name |
| createTime | Creation timestamp |

**tasks** - Contains execution history:
| Column | Description |
|--------|-------------|
| uuid | Task UUID |
| appId | Associated workflow UUID |
| appName | Workflow name |
| status | Execution status (0=pending, 1=running, 2=completed) |

## Integration with AI Assistants

### For Trae AI

Copy the `yingdao-rpa` folder to `.trae/skills/` in your workspace.

### For Other AI Assistants

Import the skill by reading `SKILL.md` and `tools/` scripts.

### Example Python Integration

```python
from tools.workflow_utils import find_workflow_by_name, build_launch_command, launch_workflow

# Find workflow UUID
result = find_workflow_by_name("日常工作")
if result:
    uuid, name = result
    cmd = build_launch_command(uuid)
    launch_workflow(uuid, name)
```

## Requirements

- ShadowBot (影刀) installed on Windows
- Python 3.7+
- SQLite3 (built into Python)

## Limitations

- Only works on Windows with ShadowBot installed
- Community version supports command-line launching only
- Enterprise version supports additional API-based launching

## Troubleshooting

### "ShadowBot not found"

Update the `SHADOWBOT_PATHS` in the scripts to match your installation path.

### "Database not found"

Make sure ShadowBot has been run at least once to initialize the database.

### Workflow doesn't start

1. Verify the UUID is correct
2. Check if ShadowBot client is properly installed
3. Try launching ShadowBot manually first

## License

MIT License

## Contributing

Issues and pull requests are welcome!