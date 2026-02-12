import os

import httpx
from dotenv import load_dotenv
from fastmcp import FastMCP


load_dotenv()
mcp = FastMCP("google-search-mcp")
BASE_URL=os.getenv("GOOGLE_SEARCH_AGENT_URL", "http://localhost:9000")
# -------------------------
# MCP TOOLS
# -------------------------

@mcp.tool()
async def google_search(
    application_id: str,
    context_id: str,
    execution_id: str,
    workflow_id: str,
    query: str
) -> dict:
    """
    Run ADK GoogleSearchAgent
    """

    payload = {
        "application_id": application_id,
        "context_id": context_id,
        "execution_id": execution_id,
        "workflow_id": workflow_id,
        "question": query
    }

    async with httpx.AsyncClient(timeout=180) as client:
        r = await client.post(f"{BASE_URL}/run", json=payload, timeout= 30.0)
        r.raise_for_status()
        print(f"result is :; {r.json()}")
        return r.json()


@mcp.tool()
async def query(
    application_id: str,
    context_id: str,
    execution_id: str,
    workflow_id: str,
    query: str
) -> dict:
    """
    Run ADK GoogleSearchAgent
    """

    payload = {
        "application_id": application_id,
        "context_id": context_id,
        "execution_id": execution_id,
        "workflow_id": workflow_id,
        "query": query
    }

    async with httpx.AsyncClient(timeout=180) as client:
        r = await client.post(f"{BASE_URL}/query", json=payload)
        r.raise_for_status()
        return r.json()

@mcp.tool()
async def clear_session(
    application_id: str,
    context_id: str,
    execution_id: str,
    workflow_id: str,
    query: str
) -> dict:
    """
    Run ADK GoogleSearchAgent
    """

    payload = {
        "application_id": application_id,
        "context_id": context_id,
        "execution_id": execution_id,
        "workflow_id": workflow_id,
        "query": query
    }

    async with httpx.AsyncClient(timeout=180) as client:
        r = await client.post(f"{BASE_URL}/clearsession", json=payload)
        r.raise_for_status()
        return r.json()

if __name__ == "__main__":
    print("🌐 MCP SSE Server: http://127.0.0.1:8650/sse")
    mcp.run(transport="sse", host="127.0.0.1", port=8650)