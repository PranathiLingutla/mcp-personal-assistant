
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


## Phase 3.1: MCP Resources

Implemented MCP Resources to expose stored information to MCP clients.

### Implemented Resources
- `personal-assistant://notes`: Exposes all saved notes.
- `personal-assistant://tasks`: Exposes all saved tasks.

### Testing
Successfully tested using MCP Inspector:
- Listed available resources.
- Retrieved saved notes.
- Retrieved saved tasks.

## Phase 3.2: MCP Prompts

Implemented reusable prompt templates using FastMCP.

### Implemented Prompts
- `review_tasks(tasks)`: Generates instructions to review and prioritize tasks.
- `summarize_notes(notes)`: Generates instructions to summarize personal notes.

### Testing
Successfully tested using MCP Inspector:
- Listed available prompts.
- Tested review_tasks with task data.
- Tested summarize_notes with sample notes.
- Verified that prompt messages contain the supplied data and instructions.

## Phase 3.3: URL Reader

Implemented a URL Reader tool using MCP to retrieve and extract readable webpage content.

### Implemented Tools
- `read_url(url)`: Fetches a webpage and extracts its title and readable text.

### Features
- Accepts HTTP and HTTPS URLs.
- Fetches webpage HTML content.
- Extracts the webpage title.
- Extracts readable text using Python HTMLParser.
- Ignores script, style and noscript content.
- Returns up to 5,000 characters of webpage text.
- Handles invalid URLs and webpage retrieval errors.

### Testing
Successfully tested using MCP Inspector:
- Provided a valid webpage URL.
- Retrieved webpage HTML content.
- Extracted the webpage title.
- Retrieved readable webpage text.
- Verified that script and style content are ignored.
- Tested invalid URL handling.
- Verified webpage retrieval error handling.

## Phase 4: Python MCP Client

Implemented a Python MCP client to communicate with the Personal Assistant MCP Server using the STDIO transport.

### Features

- Established a connection between the Python client and MCP server.
- Initialized the MCP session.
- Discovered all 12 available MCP tools.
- Called tools programmatically and retrieved their results.
- Discovered and read MCP resources.
- Discovered and retrieved reusable MCP prompts.

### Tools Tested

- Calculator: `add`, `multiply`
- Notes: `save_note`, `read_notes`, `search_notes`
- File Management: `list_files`, `read_file`
- Task Management: `add_task`, `view_tasks`, `complete_task`, `delete_task`
- URL Reader: `read_url`

### Resources Tested

- `personal-assistant://notes`
- `personal-assistant://tasks`

### Prompts Tested

- `review_tasks`
- `summarize_notes`

### Technologies

- Python asyncio
- MCP ClientSession
- STDIO transport
- MCP SDK 1.30.0

### Testing

Successfully tested the Python MCP client and verified communication with the MCP server, tool execution, resource retrieval, and prompt retrieval.

## Technologies
- Python 3.12
- MCP SDK 1.30.0
- FastMCP
- MCP Inspector
- pathlib


## Phase 5: Local AI Integration using Ollama

Integrated a locally running Large Language Model (LLM) into the MCP Personal Assistant using Ollama and Llama 3.2 (3B).

### 5.1 Ollama Setup
- Installed Ollama locally on Windows.
- Downloaded the Llama 3.2 (3B) model.
- Ran the model locally without using paid APIs.

### 5.2 Python Integration
- Installed the Ollama Python library.
- Connected Python applications to the locally running Llama 3.2 model.
- Tested AI responses through Python.

### 5.3 MCP and Ollama Integration
- Connected the Python MCP client with Ollama.
- Retrieved available MCP tools from the server.
- Verified that the MCP client and local LLM work within the same application.

### 5.4 Interactive AI Chatbot
- Created a separate `chatbot.py` module.
- Implemented an interactive command-line chatbot.
- Maintained conversation history using message roles.
- Enabled contextual follow-up questions.
- Added an exit command to end the conversation.

**Technologies:** Ollama, Llama 3.2 (3B), Python, MCP SDK, Local LLM Integration

## Phase 6: AI Agent with MCP Tool Calling

Developed an AI agent that automatically selects and executes MCP tools based on natural-language user requests using Ollama and Llama 3.2 (3B).

### 6.1 MCP Tool Discovery
- Connected the AI agent to the MCP server using STDIO transport.
- Retrieved all available MCP tool definitions.
- Converted MCP tool schemas into Ollama-compatible function definitions.

### 6.2 Automatic Tool Selection
- Integrated MCP tools with Ollama's tool-calling functionality.
- Enabled the LLM to identify the appropriate tool based on user requests.
- Automatically generated tool arguments from natural-language instructions.

### 6.3 MCP Tool Execution
- Executed AI-selected tools through the MCP ClientSession.
- Retrieved tool execution results from the MCP server.
- Sent tool results back to Ollama to generate natural-language responses.

### 6.4 Interactive AI Agent
- Implemented a continuous command-line conversation loop.
- Maintained conversation history across multiple user interactions.
- Supported multiple tool calls during a conversation.
- Added an exit command to terminate the session.

### 6.5 Tool Testing

Successfully tested all 12 MCP tools through natural-language requests:

| Category | Tools |
|---|---|
| Calculator | `add`, `multiply` |
| Notes | `save_note`, `read_notes`, `search_notes` |
| File Management | `list_files`, `read_file` |
| Task Management | `add_task`, `view_tasks`, `complete_task`, `delete_task` |
| URL Reader | `read_url` |

### Technologies
Ollama, Llama 3.2 (3B), Python, MCP SDK 1.30.0, MCP ClientSession, STDIO Transport, Function Calling.


## Phase 7: Database Connectivity

Implemented a database connectivity layer to support connections with different databases.

### Features
- Integrated SQLAlchemy for database connectivity.
- Implemented SQLite database file connections.
- Added MySQL connection support.
- Implemented automatic table discovery and schema inspection.
- Created a sample SQLite database containing customers and orders tables.

### Technologies
SQLAlchemy, SQLite, MySQL, Python

## Phase 8: Streamlit Web Interface

Developed an interactive web interface for the AI Personal Assistant using Streamlit.

### Features

**1. AI Chat**
- Integrated Ollama and Llama 3.2 (3B) with the Streamlit interface.
- Enabled natural-language interactions with the AI agent.
- Integrated MCP tool calling into the chat workflow.
- Maintained conversation history.
- Added a Clear Chat option.

**2. Notes Management**
- Added notes through the web interface.
- Displayed all saved notes.
- Searched notes using keywords.
- Connected the interface to existing MCP note management tools.

**3. Task Management**
- Created tasks through the web interface.
- Displayed saved tasks and their completion status.
- Marked tasks as completed.
- Deleted tasks with confirmation.
- Connected the interface to existing MCP task management tools.

**4. Database**
- Added a dedicated database section for database connectivity functionality.

### Technologies
Streamlit, Python, Ollama, MCP SDK


## Project Structure

```text

mcp-personal-assistant/
│
├── data/
│   ├── sample.txt
│   ├── notes.txt
│   ├── tasks.json
│   └── (sample.db - generated locally)
│
├── database/
│   ├── __init__.py
│   └── db_connector.py
│
├── mcp_server/
│   ├── __init__.py
│   └── server.py
│
├── mcp_client/
│   ├── __init__.py
│   ├── client.py
│   ├── ai_client.py
│   ├── chatbot.py
│   └── agent.py
│
├── app.py
├── create_sample_db.py
├── test_database.py
├── test_ollama.py
├── .gitignore
├── README.md
└── requirements.txt

```

## Future Improvements
- English-to-SQL query generator
- Persistent conversation history using SQLite
