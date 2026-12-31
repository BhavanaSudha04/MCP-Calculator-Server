from mcp.server.mcpserver import MCPServer

# Create MCP Server
mcp = MCPServer("Calculator")

# Create a tool
@mcp.tool()
def add(a: int, b: int) -> int:
    return a + b

# Run server using STDIO
if __name__ == "__main__":
    mcp.run(transport="stdio")
