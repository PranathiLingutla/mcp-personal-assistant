
from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("Personal Assistant")

# First MCP tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b


# Second MCP tool
@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    return a * b


# Start the server
if __name__ == "__main__":
    mcp.run()
