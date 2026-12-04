
import asyncio
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# Locate the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Configure the MCP server
server_params = StdioServerParameters(
    command=sys.executable,
    args=["-m", "mcp_server.server"],
    cwd=str(BASE_DIR)
)


async def main():

    # Connect to the MCP server
    async with stdio_client(server_params) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            # Initialize MCP connection
            await session.initialize()

            print("Connected to MCP Server successfully!")

            # Discover available tools
            tools_result = await session.list_tools()

            print("\nAvailable MCP Tools:")
            print("--------------------")

            for tool in tools_result.tools:
                print(f"- {tool.name}: {tool.description}")

            print(f"\nTotal tools available: {len(tools_result.tools)}")


            # Call the add tool
            print("\nTesting MCP Tool: add")

            result = await session.call_tool(
                "add",
                arguments={"a": 10, "b": 20}
            )

            print("Result:", result.content[0].text)

            # Call the multiply tool
            print("\nTesting MCP Tool: multiply")

            result = await session.call_tool(
                "multiply",
                arguments={"a": 5, "b": 4}
            )

            print("Result:", result.content[0].text)

            # Call the read_url tool
            print("\nTesting MCP Tool: read_url")

            result = await session.call_tool(
                "read_url",
                arguments={"url": "http://example.com"}
            )

            print("Result:", result.content[0].text)

            # Test save_note
            print("\nTesting MCP Tool: save_note")

            result = await session.call_tool(
                "save_note",
                arguments={"note": "Learning MCP Python Client"}
            )

            print("Result:", result.content[0].text)


            # Test read_notes
            print("\nTesting MCP Tool: read_notes")

            result = await session.call_tool("read_notes")

            print("Result:", result.content[0].text)

            # Test search_notes
            print("\nTesting MCP Tool: search_notes")

            result = await session.call_tool(
                "search_notes",
                arguments={"keyword": "Python"}
            )

            print("Result:", result.content[0].text)

            # Test list_files
            print("\nTesting MCP Tool: list_files")

            result = await session.call_tool("list_files")
 
            print("Result:", result.content[0].text)

            # Test read_file
            print("\nTesting MCP Tool: read_file")

            result = await session.call_tool(
                "read_file",
                arguments={"filename": "sample.txt"}
            )

            print("Result:", result.content[0].text)

            # Test add_task
            print("\nTesting MCP Tool: add_task")

            result = await session.call_tool(
                "add_task",
                arguments={"task": "Test task from Python MCP Client"}
            )

            print("Result:", result.content[0].text)


            # Test view_tasks
            print("\nTesting MCP Tool: view_tasks")

            result = await session.call_tool("view_tasks")

            print("Result:", result.content[0].text)

            # Test complete_task
            print("\nTesting MCP Tool: complete_task")

            result = await session.call_tool(
                "complete_task",
                arguments={"task_id": 2}
            )

            print("Result:", result.content[0].text)


            # Verify task completion
            print("\nVerifying task completion")

            result = await session.call_tool("view_tasks")

            print("Result:", result.content[0].text)

            # Test delete_task
            print("\nTesting MCP Tool: delete_task")

            result = await session.call_tool(
                "delete_task",
                arguments={"task_id": 3}
            )

            print("Result:", result.content[0].text)


            # Verify task deletion
            print("\nVerifying task deletion")

            result = await session.call_tool("view_tasks")

            print("Result:", result.content[0].text)

            # Discover available MCP Resources
            print("\nAvailable MCP Resources:")

            resources_result = await session.list_resources()

            for resource in resources_result.resources:
                print(f"- {resource.name}: {resource.uri}")


            # Read Notes Resource
            print("\nTesting MCP Resource: notes")

            notes_result = await session.read_resource(
                "personal-assistant://notes"
            )

            print("Result:", notes_result.contents[0].text)


            # Read Tasks Resource
            print("\nTesting MCP Resource: tasks")

            tasks_result = await session.read_resource(
                "personal-assistant://tasks"
            )

            print("Result:", tasks_result.contents[0].text)

            # Discover available MCP Prompts
            print("\nAvailable MCP Prompts:")

            prompts_result = await session.list_prompts()

            for prompt in prompts_result.prompts:
                print(f"- {prompt.name}: {prompt.description}")


            # Test review_tasks prompt
            print("\nTesting MCP Prompt: review_tasks")

            prompt_result = await session.get_prompt(
                "review_tasks",
                arguments={
                    "tasks": "Learn Python - Completed\nBuild AI Assistant - Pending"
                }
            )

            for message in prompt_result.messages:
                print("Role:", message.role)
                print("Content:", message.content.text)


            # Test summarize_notes prompt
            print("\nTesting MCP Prompt: summarize_notes")

            prompt_result = await session.get_prompt(
                "summarize_notes",
                arguments={
                    "notes": "I am learning Python. I am building an AI Personal Assistant using MCP."
                }
            )

            for message in prompt_result.messages:
                print("Role:", message.role)
                print("Content:", message.content.text)
                                                            


if __name__ == "__main__":
    asyncio.run(main())
