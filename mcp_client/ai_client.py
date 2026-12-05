import asyncio
import sys
from pathlib import Path

import ollama

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


# Locate project directory
BASE_DIR = Path(__file__).resolve().parent.parent


# Configure MCP server
server_params = StdioServerParameters(
    command=sys.executable,
    args=["-m", "mcp_server.server"],
    cwd=str(BASE_DIR)
)


async def main():

    # Connect to MCP server
    async with stdio_client(server_params) as (read_stream, write_stream):

        async with ClientSession(read_stream, write_stream) as session:

            await session.initialize()

            print("Connected to MCP Server!")

            # Discover available MCP tools
            tools_result = await session.list_tools()

            print("\nAvailable MCP Tools:")

            for tool in tools_result.tools:
                print("-", tool.name)

            # Send a question to Ollama
            print("\nConnecting to Ollama...")

            response = ollama.chat(
                model="llama3.2:3b",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You are an AI Personal Assistant. "
                            "Give simple and helpful answers."
                        )
                    },
                    {
                        "role": "user",
                        "content": "What can you help me with?"
                    }
                ]
            )

            print("\nAI Assistant Response:")
            print(response["message"]["content"])


if __name__ == "__main__":
    asyncio.run(main())