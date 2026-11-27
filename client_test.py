import asyncio
from fastmcp import Client

URL = "http://127.0.0.1:8000/mcp"

async def main():
    async with Client(URL) as client:
        hello_result = await client.call_tool("hello", {"name": "World"})
        add_result = await client.call_tool("add", {"a": 17, "b": 25})
        print("hello:", hello_result)
        print("add:", add_result)

asyncio.run(main())