import json
from urllib.request import Request, urlopen
from urllib.parse import urlparse
from html.parser import HTMLParser
from mcp.server.fastmcp import FastMCP
from pathlib import Path


class WebpageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.text_content = []
        self.title = ""
        self.inside_title = False
        self.skip_content = False

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.inside_title = True

        if tag in ["script", "style", "noscript"]:
            self.skip_content = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.inside_title = False

        if tag in ["script", "style", "noscript"]:
            self.skip_content = False

    def handle_data(self, data):
        if self.skip_content:
            return

        text = data.strip()

        if not text:
            return

        if self.inside_title:
            self.title += text
        else:
            self.text_content.append(text)

# Create an MCP server
mcp = FastMCP("Personal Assistant")


@mcp.tool()
def read_url(url: str) -> str:
    """Fetch a webpage and extract its title and readable text."""

    try:
        parsed_url = urlparse(url)

        if parsed_url.scheme not in ("http", "https") or not parsed_url.hostname:
            return "Error: Please provide a valid HTTP or HTTPS URL."

        # Fetch webpage
        request = Request(
            url,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        with urlopen(request, timeout=10) as response:
            content_type = response.headers.get("Content-Type", "")

            if "text/html" not in content_type.lower():
                return "Error: The URL does not point to an HTML webpage."

            html = response.read(1_000_000).decode("utf-8", errors="replace")

        # Extract webpage content
        parser = WebpageParser()
        parser.feed(html)

        title = parser.title.strip() or "No title found"
        content = " ".join(parser.text_content)

        if not content:
            return "No readable text found on this webpage."

        return f"Title: {title}\n\nContent:\n{content[:5000]}"

    except Exception as e:
        return f"Error reading webpage: {str(e)}"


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
def add_task(
    task: str,
    deadline: str = "",
    priority: str = "Medium"
) -> str:
    """Add a new task with an optional deadline and priority."""

    if not task.strip():
        return "Task cannot be empty."

    # Validate priority
    priority = priority.capitalize()

    if priority not in ["High", "Medium", "Low"]:
        return "Invalid priority. Choose High, Medium, or Low."

    # Validate deadline format
    if deadline:
        try:
            from datetime import date
            date.fromisoformat(deadline)
        except ValueError:
            return "Invalid deadline. Use YYYY-MM-DD format."

    tasks = load_tasks()

    new_id = max((item["id"] for item in tasks), default=0) + 1

    new_task = {
        "id": new_id,
        "task": task.strip(),
        "deadline": deadline.strip() or None,
        "priority": priority,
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


# Resource 1: Expose all saved notes
@mcp.resource("personal-assistant://notes")
def notes_resource() -> str:
    """Provide all saved notes as an MCP resource."""

    if not NOTES_FILE.exists():
        return "No notes found."

    notes = NOTES_FILE.read_text(encoding="utf-8").strip()

    if not notes:
        return "No notes found."

    return notes


# Resource 2: Expose all saved tasks
@mcp.resource("personal-assistant://tasks")
def tasks_resource() -> str:
    """Provide all saved tasks as an MCP resource."""

    tasks = load_tasks()

    if not tasks:
        return "No tasks found."

    return json.dumps(tasks, indent=4)


# Prompt 1: Review tasks
@mcp.prompt()
def review_tasks(tasks: str) -> str:
    """Create a prompt to review and prioritize tasks."""

    return f"""
    You are a personal productivity assistant.

    Review the following task list:

    {tasks}

    Please:
    1. Identify pending tasks.
    2. Identify completed tasks.
    3. Suggest priorities for pending tasks.
    4. Recommend which task to complete first.
    """


# Prompt 2: Summarize notes
@mcp.prompt()
def summarize_notes(notes: str) -> str:
    """Create a prompt to summarize personal notes."""

    return f"""
    You are a helpful personal assistant.

    Summarize the following notes:

    {notes}

    Please:
    1. Identify the main topics.
    2. Extract important information.
    3. Present the key points as bullet points.
    4. Keep the summary simple and clear.
    """


# Start the server
if __name__ == "__main__":
    mcp.run()
