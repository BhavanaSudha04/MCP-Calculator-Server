import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    # Configure the MCP Server
    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(Path(__file__).with_name("server.py"))]
    )

    # Connect Client to Server
    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            # Initialize connection
            await session.initialize()

            # Get available tools
            tools = await session.list_tools()
            print("Available tools:", tools)

            # Call calculator tool
            result = await session.call_tool(
                "add",
                arguments={"a": 100, "b": 200}
            )

            print("\nCalculator Result:")

            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)


asyncio.run(main())