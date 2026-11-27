# MCP_basics

Minimal [FastMCP](https://github.com/jlowin/fastmcp) example: HTTP MCP server with `hello` and `add` tools, plus an async client.

## Setup

```bash
pip install fastmcp
```

## Run

Terminal 1 — start the server:

```bash
python server.py
```

Terminal 2 — call tools from the client:

```bash
python client_test.py
```

Server URL: `http://127.0.0.1:8000/mcp`