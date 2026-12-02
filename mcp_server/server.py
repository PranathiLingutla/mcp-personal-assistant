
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


# Start the server
if __name__ == "__main__":
    mcp.run()
