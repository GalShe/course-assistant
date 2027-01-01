# Course Assistant

A course assistant that manages courses and assignments in natural language.
It uses Claude, LangChain, and an MCP server that provides seven tools for
reading and writing JSON files.

The MCP server supports both Streamable HTTP and STDIO communication,
allowing different clients to use the same tools.

## Setup (Windows)

```bash
git clone https://github.com/GalShe/course-assistant.git
cd course-assistant
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Create a file named `.env` in the project folder with your own API key:

```env
ANTHROPIC_API_KEY=your-key-here
```

Do not upload the `.env` file to GitHub.

## Run with Streamable HTTP

Start the MCP server in one terminal:

```bash
python mcp_server.py
```

The server listens on:

```text
http://localhost:8001/mcp
```

Keep the server running and open another terminal.

### Discover MCP Tools

```bash
python discover_tools.py
```

This script connects to the MCP server and prints the name,
description, and input schema of each available tool.

### Manual MCP Client

```bash
python mcp_loop.py
```

This script uses Claude with a manual tool-calling loop.
It discovers the tools from the server, executes requested tools,
and prints their names, parameters, results, and the final answer.

## Run the LangChain Agent (STDIO)

Stop the HTTP server if it is still running.

```bash
python agent.py
```

The agent automatically starts the MCP server using STDIO.
There is no need to start the server manually.

The user can enter questions in natural language.
Conversation history is maintained throughout the session,
and the number of messages sent to the agent is printed
for each request.

Type `exit` to end the conversation.

## Connect to Claude Desktop

Open Claude Desktop and go to:

Settings > Desktop app > Extensions > Local MCP servers > Edit config

Add the following configuration to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "courses": {
      "command": "C:\\course-assistant\\.venv\\Scripts\\python.exe",
      "args": [
        "C:\\course-assistant\\mcp_server.py",
        "stdio"
      ]
    }
  }
}
```

Adjust the paths according to your project location.
Keep any existing configuration settings.

Completely close and reopen Claude Desktop.

Claude Desktop will automatically start the MCP server
and discover its tools.

Both Claude Desktop and the LangChain agent use the same JSON files.
Changes made through one client are available to the other.

## Available Tools

- `get_today` - returns the current date.
- `get_courses` - returns all courses.
- `get_assignments` - returns assignments for a specific course.
- `get_upcoming_deadlines` - returns upcoming assignments.
- `add_course` - adds a new course and prevents duplicate courses.
- `add_assignment` - adds an assignment to an existing course.
- `add_note` - adds a note to a course.

## Files

- `mcp_server.py` - the MCP server and its seven tools.
- `discover_tools.py` - discovers and displays available MCP tools.
- `mcp_loop.py` - the manual MCP tool-calling client.
- `agent.py` - the LangChain agent with conversation history and STDIO.
- `requirements.txt` - project dependencies.
- `data/` - JSON files containing courses, assignments, and notes.
- `screenshots/` - screenshots from the experiments.
- `submission.pdf` - Part 1 submission.
- `submission2.pdf` - Part 2 submission.

Data files are updated through the MCP tools.
Do not edit the JSON files manually.