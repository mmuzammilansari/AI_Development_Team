# MCP server: build and run locally

Run the following commands in PowerShell from this directory (`mcp-server`):

```powershell
docker build --no-cache -t mcp-server:latest .
docker rm -f mcp-server 2>$null
docker run -d --name mcp-server -p 8000:8000 mcp-server:latest
docker logs -f mcp-server
```

The final `.` in the build command means the current directory. If your prompt is
`PS D:\final_development\mcp-server>`, do not append `mcp-server` to the build
path; that would look for a nested `mcp-server\mcp-server` directory.

The server uses FastMCP's HTTP transport at `http://localhost:8000/mcp`. This is
an MCP protocol endpoint, not a web page to browse. To check that the host can
reach the published port from PowerShell, use:

```powershell
Test-NetConnection localhost -Port 8000
```

For a protocol-level check, connect an MCP client to `http://localhost:8000/mcp`.
Opening the endpoint with a browser sends a plain GET request, which is not a
valid MCP client session and may show an empty response.
