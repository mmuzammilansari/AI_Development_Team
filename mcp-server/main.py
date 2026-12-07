from fastmcp import FastMCP
import httpx

HEADERS = {"User-Agent": "mcp-class-demo/1.0", "Accept": "application/json"}

mcp = FastMCP("My MCP Server")

@mcp.tool
def greet(name: str) -> str:
    return f"Hello, {name}!"

async def get_json(url: str, params: dict | None = None):
    """Small helper: GET a URL and return parsed JSON. Raises on HTTP errors."""
    async with httpx.AsyncClient(headers=HEADERS, timeout=10, follow_redirects=True) as client:
        r = await client.get(url, params=params)
        r.raise_for_status()
        return r.json()

@mcp.tool
async def random_joke()-> str:
    data = await get_json(
         "https://v2.jokeapi.dev/joke/Programming",
        {"safe-mode": "",
         "type": "single",
         "blacklistFlags": "nsfw,religious,political,racist,sexist,explicit"},
    )
    return data["joke"]


if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
