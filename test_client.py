import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    
    
    # Tell the client how to LAUNCH the server
    server_params = StdioServerParameters(
        command = "python",
        args = ["server.py"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # 1 - handshake
            print("Initializing...")
            await session.initialize()
            print("Connected to MCP Server")

            # 2 - discover tools
            tools = await session.list_tools() 
            print(f"\nTools exposed by server:")
            for t in tools.tools:
                
                print(f"    - {t.name}: {t.description}")

            # 3 - Call a tool
            result = await session.call_tool(
                "calculator",
                arguments = {"expression": "99 * 12"}
            )
            print(f"\ncalculator('99 * 12') → {result.content[0].text}")
                  

            result = await session.call_tool(
                "word_count",
                arguments = {"text": "MCP is the USB C of AI applications"}
            )
            print(f"word_count(...) → {result}")


asyncio.run(main())
            