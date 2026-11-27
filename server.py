from fastmcp import FastMCP

mcp = FastMCP("demo-server")

@mcp.tool
def hello(name: str)->str:
    """Greet by taking user name as input """
    return f"Hello,{name}"


@mcp.tool
def add(a: int, b: int) -> int:
    """Return the sum of two numbers"""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=8000)