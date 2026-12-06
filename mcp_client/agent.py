import ollama
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

BASE_DIR = Path(__file__).resolve().parent.parent

server_params = StdioServerParameters(
    command=sys.executable,
    args=["-m", "mcp_server.server"],
    cwd=str(BASE_DIR)
)


def convert_mcp_tools_to_ollama(mcp_tools):
    ollama_tools = []

    for tool in mcp_tools:
        ollama_tool = {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or "",
                "parameters": tool.inputSchema
            }
        }

        ollama_tools.append(ollama_tool)

    return ollama_tools




async def main():
    async with stdio_client(server_params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            print("Connected to MCP Server!")

            tools_result = await session.list_tools()
            ollama_tools = convert_mcp_tools_to_ollama(tools_result.tools)

            print("\nConverted tools for Ollama:")
            for tool in ollama_tools:
                print("-", tool["function"]["name"])

            print("\nTotal tools:", len(ollama_tools))
            print("\nAI Personal Assistant is ready!")
            print("Type 'exit' to quit.")

            messages = [
                {
                    "role": "system",
                    "content": (
                        "You are an AI Personal Assistant. "
                        "Use the available tools whenever the user clearly requests an action "
                        "that can be performed by those tools. "
                        "Do not invent tool results. "
                        "Never execute a tool just because the user replies with a vague word "
                        "such as yes, no, okay, or sure. "
                        "If the user's intention is unclear, ask a clarification question. "
                        "Never guess task IDs, note contents, or file names. "
                        "Before modifying or deleting data, make sure the user has explicitly "
                        "requested that specific action."
                    )
                }
            ]

            while True:
                user_input = input("\nYou: ").strip()

                if user_input.lower() == "exit":
                    print("Assistant: Goodbye!")
                    break

                if not user_input:
                    continue

                messages.append({
                    "role": "user",
                    "content": user_input
                })

                response = ollama.chat(
                    model="llama3.2:3b",
                    messages=messages,
                    tools=ollama_tools
                )

                assistant_message = response["message"]

                if assistant_message.tool_calls:
                    messages.append(assistant_message)

                    for tool_call in assistant_message.tool_calls:
                        tool_name = tool_call.function.name
                        arguments = tool_call.function.arguments

                        print("\nTool Selected:", tool_name)
                        print("Arguments:", arguments)

                        result = await session.call_tool(
                            tool_name,
                            arguments
                        )

                        tool_result = "\n".join(
                            item.text for item in result.content
                            if hasattr(item, "text")
                        )

                        messages.append({
                            "role": "tool",
                            "content": tool_result,
                            "name": tool_name
                        })

                    final_response = ollama.chat(
                        model="llama3.2:3b",
                        messages=messages,
                        tools=ollama_tools
                    )

                    assistant_reply = final_response["message"]["content"]

                else:
                    assistant_reply = assistant_message.content

                print("\nAssistant:", assistant_reply)

                messages.append({
                    "role": "assistant",
                    "content": assistant_reply
                })


if __name__ == "__main__":
    asyncio.run(main())

