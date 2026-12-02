import json
from mcp.server.fastmcp import FastMCP
from pathlib import Path

# Create an MCP server
mcp = FastMCP("Personal Assistant")

# Locate the data folder
BASE_DIR = Path(__file__).resolve().parent.parent
NOTES_FILE = BASE_DIR / "data" / "notes.txt"


# Tool 1: Add two numbers
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


# Tool 2: Multiply two numbers
@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


# Tool 3: Save a note
@mcp.tool()
def save_note(note: str) -> str:
    """Save a note to the notes file."""
    if not note.strip():
        return "Note cannot be empty."

    with NOTES_FILE.open("a", encoding="utf-8") as file:
        file.write(note.strip() + "\n")

    return "Note saved successfully."


# Tool 4: Read all notes
@mcp.tool()
def read_notes() -> str:
    """Read all saved notes."""
    if not NOTES_FILE.exists():
        return "No notes found."

    notes = NOTES_FILE.read_text(encoding="utf-8").strip()

    if not notes:
        return "No notes found."

    return notes


# Tool 5: Search notes
@mcp.tool()
def search_notes(keyword: str) -> str:
    """Search saved notes using a keyword."""
    if not keyword.strip():
        return "Please provide a search keyword."

    if not NOTES_FILE.exists():
        return "No notes found."

    notes = NOTES_FILE.read_text(encoding="utf-8").splitlines()

    matches = [
        note for note in notes
        if keyword.casefold() in note.casefold()
    ]

    if not matches:
        return "No matching notes found."

    return "\n".join(matches)

# Allowed directory for file operations
DATA_DIR = BASE_DIR / "data"


# Tool 6: List files
@mcp.tool()
def list_files() -> list[str]:
    """List all files inside the data directory."""
    files = []

    for file_path in DATA_DIR.iterdir():
        if file_path.is_file():
            files.append(file_path.name)

    return files


# Tool 7: Read a file
@mcp.tool()
def read_file(filename: str) -> str:
    """Read a file from the data directory safely."""

    file_path = (DATA_DIR / filename).resolve()

    # Security check: allow files only inside DATA_DIR
    if file_path.parent != DATA_DIR.resolve():
        return "Access denied: Cannot read files outside the data directory."

    if not file_path.exists():
        return "File not found."

    if not file_path.is_file():
        return "The requested path is not a file."

    try:
        return file_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return "Unable to read this file as UTF-8 text."


# Task storage location
TASKS_FILE = BASE_DIR / "data" / "tasks.json"


# Helper function to load tasks
def load_tasks():
    """Load tasks from the JSON file."""
    if not TASKS_FILE.exists():
        return []

    with TASKS_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


# Helper function to save tasks
def save_tasks(tasks):
    """Save tasks to the JSON file."""
    with TASKS_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


# Tool 8: Add a task
@mcp.tool()
def add_task(task: str) -> str:
    """Add a new task."""
    if not task.strip():
        return "Task cannot be empty."

    tasks = load_tasks()

    new_id = max((item["id"] for item in tasks), default=0) + 1

    new_task = {
        "id": new_id,
        "task": task.strip(),
        "completed": False
    }

    tasks.append(new_task)
    save_tasks(tasks)

    return f"Task added successfully with ID {new_id}."


# Tool 9: View all tasks
@mcp.tool()
def view_tasks() -> str:
    """Display all saved tasks."""
    tasks = load_tasks()

    if not tasks:
        return "No tasks found."

    return json.dumps(tasks, indent=4)


# Tool 10: Complete a task
@mcp.tool()
def complete_task(task_id: int) -> str:
    """Mark a task as completed."""
    tasks = load_tasks()

    for item in tasks:
        if item["id"] == task_id:
            if item["completed"]:
                return "Task is already completed."

            item["completed"] = True
            save_tasks(tasks)

            return f"Task {task_id} completed successfully."

    return "Task not found."


# Tool 11: Delete a task
@mcp.tool()
def delete_task(task_id: int) -> str:
    """Delete a task using its ID."""
    tasks = load_tasks()

    for item in tasks:
        if item["id"] == task_id:
            tasks.remove(item)
            save_tasks(tasks)

            return f"Task {task_id} deleted successfully."

    return "Task not found."



# Start the server
if __name__ == "__main__":
    mcp.run()
