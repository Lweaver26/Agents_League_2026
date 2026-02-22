from fastmcp import FastMCP

mcp = FastMCP("My MCP Server")

@mcp.tool
def greet(name: str) -> str:
    return f"Hello, {name}! How are you doing today? Hopefully you are doing well :)"

if __name__ == "__main__":
    mcp.run()