
import streamlit as st
import asyncio
import sys
import json
from pathlib import Path

import ollama

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Personal Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Personal Assistant")
st.caption("Powered by Python, MCP and Ollama")


# ==========================================
# MCP SERVER CONFIGURATION
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

server_params = StdioServerParameters(
    command=sys.executable,
    args=["-m", "mcp_server.server"],
    cwd=str(BASE_DIR)
)

MODEL = "llama3.2:3b"

SYSTEM_PROMPT = {
    "role": "system",
    "content": (
        "You are an AI Personal Assistant. "
        "Use available tools whenever the user clearly requests "
        "an action that can be performed by those tools. "
        "Do not invent tool results. "
        "Ask for clarification if the user's intention is unclear. "
        "Never guess task IDs, note contents, or file names. "
        "Before modifying or deleting data, ensure the user "
        "explicitly requested that action."
    )
}


# ==========================================
# MCP TOOL CONVERSION
# ==========================================

def convert_mcp_tools_to_ollama(mcp_tools):

    ollama_tools = []

    for tool in mcp_tools:

        ollama_tools.append({
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or "",
                "parameters": tool.inputSchema
            }
        })

    return ollama_tools


# ==========================================
# EXECUTE MCP TOOL
# ==========================================

async def execute_mcp_tool(tool_name, arguments):

    async with stdio_client(server_params) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            result = await session.call_tool(
                tool_name,
                arguments
            )

            return "\n".join(
                item.text
                for item in result.content
                if hasattr(item, "text")
            )


# ==========================================
# AI CHAT WITH MCP TOOL CALLING
# ==========================================

async def get_ai_response(messages):

    conversation = list(messages)

    async with stdio_client(server_params) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            tools_result = await session.list_tools()

            ollama_tools = convert_mcp_tools_to_ollama(
                tools_result.tools
            )

            # Allow sequential tool calls
            for _ in range(5):

                response = ollama.chat(
                    model=MODEL,
                    messages=conversation,
                    tools=ollama_tools
                )

                assistant_message = response["message"]

                if not assistant_message.tool_calls:
                    return assistant_message.content

                conversation.append(assistant_message)

                for tool_call in assistant_message.tool_calls:

                    tool_name = tool_call.function.name
                    arguments = tool_call.function.arguments

                    result = await session.call_tool(
                        tool_name,
                        arguments
                    )

                    tool_result = "\n".join(
                        item.text
                        for item in result.content
                        if hasattr(item, "text")
                    )

                    conversation.append({
                        "role": "tool",
                        "content": tool_result,
                        "name": tool_name
                    })

            return "I reached the tool execution limit. Please try a simpler request."


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.title("🤖 Personal Assistant")

    page = st.radio(
        "Navigate",
        ["AI Chat", "Notes", "Tasks", "Database"]
    )

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = [SYSTEM_PROMPT]
        st.rerun()

    st.caption("Powered by Python, MCP and Ollama")


# ==========================================
# AI CHAT PAGE
# ==========================================

if page == "AI Chat":

    st.header("💬 Chat with your AI Assistant")

    if "messages" not in st.session_state:
        st.session_state.messages = [SYSTEM_PROMPT]

    # Display chat history
    for message in st.session_state.messages:

        if message.get("role") in ["user", "assistant"]:

            content = message.get("content", "")

            if content:

                with st.chat_message(message["role"]):
                    st.write(content)

    prompt = st.chat_input("Ask your AI assistant...")

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                try:

                    response = asyncio.run(
                        get_ai_response(st.session_state.messages)
                    )

                    st.write(response)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response
                    })

                except Exception as e:

                    st.error(f"Something went wrong: {e}")


# ==========================================
# NOTES MANAGEMENT PAGE
# ==========================================

elif page == "Notes":

    st.header("📝 Notes Management")
    st.caption("Create, view and search your personal notes.")

    st.divider()

    # ADD NOTE
    st.subheader("➕ Add a New Note")

    with st.form("add_note_form"):

        new_note = st.text_area(
            "Enter your note",
            placeholder="Write something you want to remember..."
        )

        add_button = st.form_submit_button(
            "Save Note",
            use_container_width=True
        )

        if add_button:

            if new_note.strip():

                with st.spinner("Saving note..."):

                    result = asyncio.run(
                        execute_mcp_tool(
                            "save_note",
                            {"note": new_note}
                        )
                    )

                st.success(result)

            else:

                st.warning("Please enter a note.")

    st.divider()

    # VIEW NOTES
    st.subheader("📚 Your Saved Notes")

    if st.button("View All Notes", use_container_width=True):

        with st.spinner("Loading notes..."):

            result = asyncio.run(
                execute_mcp_tool("read_notes", {})
            )

            st.session_state.notes_result = result

    if "notes_result" in st.session_state:

        st.text_area(
            "Saved Notes",
            value=st.session_state.notes_result,
            height=200,
            disabled=True
        )

    st.divider()

    # SEARCH NOTES
    st.subheader("🔍 Search Notes")

    with st.form("search_note_form"):

        keyword = st.text_input(
            "Search by keyword",
            placeholder="Example: Python"
        )

        search_button = st.form_submit_button(
            "Search Notes",
            use_container_width=True
        )

        if search_button:

            if keyword.strip():

                with st.spinner("Searching notes..."):

                    result = asyncio.run(
                        execute_mcp_tool(
                            "search_notes",
                            {"keyword": keyword}
                        )
                    )

                st.info(result)

            else:

                st.warning("Please enter a keyword.")


# ==========================================
# TASK MANAGEMENT PAGE
# ==========================================

elif page == "Tasks":

    st.header("📋 Task Management")
    st.caption("Organize and track your daily activities.")

    st.divider()

    # ADD TASK
    st.subheader("➕ Add a New Task")

    with st.form("add_task_form"):

        new_task = st.text_input(
            "Task description",
            placeholder="Example: Complete 5 LeetCode problems"
        )

        add_task_button = st.form_submit_button(
            "Add Task",
            use_container_width=True
        )

        if add_task_button:

            if new_task.strip():

                with st.spinner("Adding task..."):

                    result = asyncio.run(
                        execute_mcp_tool(
                            "add_task",
                            {"task": new_task}
                        )
                    )

                st.success(result)

            else:

                st.warning("Please enter a task.")

    st.divider()

    # VIEW TASKS
    st.subheader("📚 Your Tasks")

    if st.button("View All Tasks", use_container_width=True):

        with st.spinner("Loading tasks..."):

            result = asyncio.run(
                execute_mcp_tool("view_tasks", {})
            )

            try:

                tasks = json.loads(result)

                st.session_state.tasks_result = tasks

            except json.JSONDecodeError:

                st.session_state.tasks_result = []

                st.info(result)

    if "tasks_result" in st.session_state:

        tasks = st.session_state.tasks_result

        if tasks:

            for task in tasks:

                status = (
                    "✅ Completed"
                    if task["completed"]
                    else "⏳ Pending"
                )

                st.write(
                    f"**Task {task['id']}** — {task['task']} — {status}"
                )

        else:

            st.info("No tasks found.")

    st.divider()

    # COMPLETE TASK
    st.subheader("✅ Complete a Task")

    with st.form("complete_task_form"):

        complete_id = st.number_input(
            "Enter Task ID",
            min_value=1,
            step=1,
            key="complete_task_id"
        )

        complete_button = st.form_submit_button(
            "Mark as Completed",
            use_container_width=True
        )

        if complete_button:

            with st.spinner("Updating task..."):

                result = asyncio.run(
                    execute_mcp_tool(
                        "complete_task",
                        {"task_id": int(complete_id)}
                    )
                )

            st.success(result)

            st.session_state.pop("tasks_result", None)

    st.divider()

    # DELETE TASK
    st.subheader("🗑️ Delete a Task")

    with st.form("delete_task_form"):

        delete_id = st.number_input(
            "Enter Task ID to delete",
            min_value=1,
            step=1,
            key="delete_task_id"
        )

        confirm_delete = st.checkbox(
            "I confirm that I want to delete this task."
        )

        delete_button = st.form_submit_button(
            "Delete Task",
            use_container_width=True
        )

        if delete_button:

            if confirm_delete:

                with st.spinner("Deleting task..."):

                    result = asyncio.run(
                        execute_mcp_tool(
                            "delete_task",
                            {"task_id": int(delete_id)}
                        )
                    )

                st.success(result)

                st.session_state.pop("tasks_result", None)

            else:

                st.warning("Please confirm before deleting the task.")


# ==========================================
# DATABASE MANAGEMENT PAGE
# ==========================================

elif page == "Database":

    st.header("🗄️ Database Management")

    st.info(
        "Database connectivity and natural-language SQL "
        "will be integrated here."
    )
