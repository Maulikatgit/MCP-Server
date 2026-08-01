from pathlib import Path

from fastmcp import FastMCP

mcp = FastMCP("Filesystem")

WORKSPACE = Path("./workspace")

@mcp.tool
def hello():
    return "Hello From Filesystem MCP"

def read_file(filename: str):
    path = WORKSPACE / filename
    return path.read_text()

def write_file(filename: str, content: str):
    path = WORKSPACE / filename
    path.write_text(content)
    return path  + "is Created"


if __name__ == "__main__":
    mcp.run()