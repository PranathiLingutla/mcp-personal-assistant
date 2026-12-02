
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
- File management tools
- Task management tools
- MCP resources and prompts
- AI agent integration using Ollama
- Streamlit chatbot interface
