# MCP SSE Server

🌐 **MCP SSE Server**: A server implementation for managing tools and workflows using the FastMCP framework. This project integrates with the ADK GoogleSearchAgent to perform various operations such as searching, querying, and clearing sessions.

## Features

- **Google Search Tool**: Execute search queries using the ADK GoogleSearchAgent.
- **Query Tool**: Perform custom queries.
- **Session Management**: Clear sessions for workflows.
- **FastMCP Integration**: Leverages the FastMCP framework for tool management.
- **SSE Transport**: Runs on Server-Sent Events (SSE) for real-time communication.

## Requirements

- Python 3.9+
- `pip` for dependency management
- `httpx` for HTTP requests
- `python-dotenv` for environment variable management
- `FastMCP` framework

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   

## ⚙️ Configuration

### 1️⃣ Start the Simple Google Search Agent

Make sure the **simplegooglesearchagent** service is running first.  
The MCP server depends on this agent endpoint being available.

---

### 2️⃣ Update the `.env` File

Open the `.env` file and set the agent base URL to your running agent service.

Example:

```env
GOOGLE_SEARCH_AGENT_URL=http://localhost:9000
```

## 🧪 Testing the MCP Server via GitHub Copilot (VS Code)

### 1️⃣ Open the Project in VS Code

Open your project folder in VS Code.

Ensure the `.vscode` folder exists at the project root and contains the MCP configuration file:.vscode/mcp.json

---

### 2️⃣ Verify MCP Configuration

Open `.vscode/mcp.json` and confirm your server entry:

```json
{
  "servers": {
    "my-remote-server": {
      "type": "sse",
      "url": "http://localhost:8650/sse"
    }
  }
}
```

### 3️⃣ Start the MCP Server
 Go to .vscode/mcp.json where you can find teh start button. Click on it to start the server.
 
### 4️⃣ Open Copilot Chat

Open Copilot chat and use teh following prompt
```
Use the my-remote-server MCP tool to perform a Google search for a recent and exciting innovation news story.
Pass the following parameters exactly as provided:

application_id: c8c694bf-bb6f-448c-8e22-51689db95e93
context_id: f48419c4-a61a-4a3c-ade1-abe87d0c49de
workflow_id: 9bd61b60-6272-4c95-b206-16976b3e188d
execution_id: 9816c05a-b62e-4f71-9b6e-93fe00ea13b

Search query: "What is the capital of India?"

Return the tool response and summarize the result clearly.

```