"""MCP starter exposing PDF MASTERS API tools.
Set PDF_MASTERS_API_URL to the deployed backend URL before running.
"""
import os
import httpx
from mcp.server.fastmcp import FastMCP

API = os.getenv("PDF_MASTERS_API_URL", "http://localhost:8000")
mcp = FastMCP("PDF MASTERS")

@mcp.tool()
async def service_status() -> str:
    """Check whether the PDF MASTERS API is reachable."""
    async with httpx.AsyncClient(timeout=20) as client:
        r = await client.get(f"{API}/health")
        r.raise_for_status()
        return r.text

if __name__ == "__main__":
    mcp.run()
