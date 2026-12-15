# PostgreSQL MCP Server with Groq LLM Integration

An AI-powered PostgreSQL database assistant built using **Python, Model Context Protocol (MCP), FastMCP, and Groq LLM**. This project enables users to interact with a PostgreSQL database using natural language. The LLM identifies the appropriate database operation, invokes the corresponding MCP tool, and generates a human-readable response.

## 🚀 Overview

This project demonstrates how Large Language Models (LLMs) can interact with external systems through the Model Context Protocol (MCP).

Instead of writing SQL queries manually, users can interact with the database using natural language.

For example:

- "Show all users from the database."
- "Add a new user named John with email john@gmail.com."

The Groq LLM interprets the request, selects the appropriate MCP tool, and delegates the operation to the PostgreSQL MCP server.

## 🏗️ Architecture

```text
              User
                |
                v
          Natural Language
                |
                v
          Groq LLM
        (Tool Selection)
                |
                v
           MCP Client
                |
          MCP Protocol
             (stdio)
                |
                v
        PostgreSQL MCP Server
             (FastMCP)
                |
          Available Tools
           /          \
          v            v
     get_users     insert_users
          \            /
           v          v
          PostgreSQL
                |
                v
          Tool Results
                |
                v
             MCP Client
                |
                v
             Groq LLM
                |
                v
        Natural Language Response
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| FastMCP | MCP server implementation |
| MCP Python SDK | MCP client-server communication |
| Groq API | LLM inference and tool calling |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Pydantic | Tool argument schema generation |

## ✨ Features

### 1. PostgreSQL MCP Server

Implemented an MCP server using FastMCP to expose database operations as reusable tools.

Currently available tools:

- **get_users:** Retrieves user records from the PostgreSQL database.
- **insert_users:** Inserts new user records into the database.

### 2. Dynamic Tool Discovery

The MCP client retrieves available tools dynamically using `session.list_tools()`.

Tool names, descriptions, and input schemas are converted into the function-calling format expected by the Groq API.

This avoids manually defining each tool in the LLM integration.

### 3. LLM-Based Tool Calling

Integrated Groq LLM to:

- Understand natural-language user requests.
- Identify the appropriate MCP tool.
- Generate the required tool arguments.
- Receive tool execution results.
- Generate contextual responses.

### 4. Asynchronous MCP Communication

Uses Python's asynchronous programming capabilities to establish MCP client-server communication through standard input/output (stdio).

### 5. Database Transaction Management

Uses SQLAlchemy session management with commit, rollback, refresh, and close operations to manage database transactions.

## 📂 Project Structure

```text
postgresql-mcp-server/
│
├── backend/
│   ├── client.py
│   ├── mcpserver.py
│   ├── database.py
│   ├── models.py
│   └── logger.py
│
├── database/
│   └── schema.sql
│
├── .gitignore
├── requirements.txt
└── README.md
```

*Note: Update the file names and folders above to match your final repository structure.*

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10+
- PostgreSQL
- Groq API key

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/postgresql-mcp-server.git

cd postgresql-mcp-server
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```powershell
venv\Scripts\activate
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key

DATABASE_URL=your_postgresql_connection_string
```

Never commit your `.env` file or expose API keys and database credentials.

### 5. Run the application

Start the MCP client:

```bash
python backend/client.py
```

The client launches the MCP server as a subprocess using stdio transport, initializes the MCP session, discovers available tools, and connects them to the Groq LLM.

## 💬 Example Interaction

**User:**

```text
Add a user to the users table where
name is Khan and email is khan@gmail.com
```

**LLM Tool Selection:**

```json
{
  "name": "khan",
  "email": "khan@gmail.com"
}
```

**MCP Client:**

Invokes the `insert_users` tool with the generated arguments.

**MCP Server:**

Executes the database insertion operation and returns the result.

**LLM Response:**

```text
User Khan has been successfully
added to the database.
```

## 🔄 Tool Calling Workflow

1. The MCP client establishes a connection with the MCP server.
2. The client retrieves available tools and their input schemas.
3. Tool definitions are converted into Groq-compatible function schemas.
4. The user submits a natural-language request.
5. Groq identifies the appropriate tool and generates its arguments.
6. The MCP client executes the requested tool.
7. The MCP server performs the database operation.
8. The tool execution result is returned to the LLM.
9. The LLM generates the final response.

## 🔮 Future Enhancements

- Add tools for updating and deleting users.
- Implement dynamic SQL query generation with appropriate safeguards.
- Introduce role-based access control.
- Add support for multiple database MCP servers.
- Integrate LangGraph for multi-step agent workflows.
- Implement conversational memory.
- Add human approval for database write operations.

## 🔐 Security Considerations

- Store API keys and database credentials in environment variables.
- Validate all tool arguments before database operations.
- Apply appropriate database permissions.
- Require user confirmation for sensitive write and delete operations.
- Avoid exposing sensitive database records to the LLM unnecessarily.

## 👨‍💻 Author

Developed as a hands-on project to explore the integration of Large Language Models, Model Context Protocol, and relational databases using Python.

---

**Technologies:** Python | FastMCP | MCP | Groq | PostgreSQL | SQLAlchemy
