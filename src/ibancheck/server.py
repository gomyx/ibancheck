"""MCP entry point: exposes the functions in core.py as tools over stdio."""
from mcp.server.fastmcp import FastMCP
from . import core

mcp = FastMCP("ibancheck")
mcp.tool()(core.validate)
mcp.tool()(core.check_digits)
mcp.tool()(core.normalize)

def main() -> None:
    mcp.run()

if __name__ == "__main__":
    main()
