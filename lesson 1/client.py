from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client
import asyncio
import traceback


# Define a server params

server_params = StdioServerParameters(
    command='uv',
    args=['run', 'weather.py']
)

async def run():
    try:
        async with stdio_client(server_params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()


                tools = await session.list_tools()

                print("Available tools ", tools)


                result = await session.call_tool("get_weather", arguments={"location":"california"})

                print("Result", result)
    except Exception as e:
        print("An Error Occured")
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(run())