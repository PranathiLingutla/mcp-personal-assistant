
# AI Personal Assistant using MCP

## About
An AI Personal Assistant built using Python and Model Context Protocol (MCP).

The project aims to build a personal assistant that can interact with different tools through MCP and eventually integrate with a local AI model.

## Phase 1: MCP Server Setup

Created a Python MCP server using FastMCP.

### Implemented Tools
- `add(a, b)`: Adds two numbers.
- `multiply(a, b)`: Multiplies two numbers.

### Testing
Both tools were successfully tested using MCP Inspector.

| Tool | Input | Output |
|---|---|---|
| add | 10, 20 | 30 |
| multiply | 5, 4 | 20 |

## Phase 2.1: Notes Management

Implemented note management functionality using MCP tools.

### Implemented Tools
- `save_note(note)`: Saves a note to a local text file.
- `read_notes()`: Reads all saved notes.
- `search_notes(keyword)`: Searches saved notes using a keyword.

### Storage
Notes are stored locally in `data/notes.txt` and persist between server restarts.

### Testing
Successfully tested using MCP Inspector:
- Saved multiple notes.
- Retrieved all saved notes.
- Searched notes using keywords.
- Verified persistent note storage.


## Phase 2.2: File Management

Implemented file management functionality using MCP tools.

### Implemented Tools
- `list_files()`: Lists files inside the project's data directory.
- `read_file(filename)`: Reads the contents of a selected file.

### Security
- Restricts file reading to the allowed data directory.
- Prevents directory traversal attempts using paths such as `../README.md`.
- Handles missing files and non-text files safely.

### Testing
Successfully tested using MCP Inspector:
- Listed available files.
- Read sample.txt successfully.
- Verified that attempts to access files outside the data directory are denied.


## Phase 2.3: Task Management

Implemented task management functionality using MCP tools.

### Implemented Tools
- `add_task(task)`: Adds a new task with a unique ID.
- `view_tasks()`: Displays all saved tasks.
- `complete_task(task_id)`: Marks a task as completed.
- `delete_task(task_id)`: Deletes a task using its ID.

### Storage
Tasks are stored locally in `data/tasks.json` using JSON format.

### Testing
Successfully tested using MCP Inspector:
- Added multiple tasks.
- Viewed all tasks.
- Marked tasks as completed.
- Deleted tasks.
- Verified invalid task ID handling.
- Verified task persistence in JSON storage.


## Technologies
- Python 3.12
- MCP SDK 1.30.0
- FastMCP
- MCP Inspector
- pathlib

## Project Structure

```text
mcp-personal-assistant/
├── data/
│   ├── sample.txt
│   └── notes.txt
├── mcp_server/
│   └── server.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Future Improvements
- MCP resources and prompts
- AI agent integration using Ollama
- Streamlit chatbot interface
