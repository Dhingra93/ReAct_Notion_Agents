<div align="center">

# ReAct Notion Planner Agent

**A tool-using AI assistant for managing a Notion planner and checking current weather.**

Ask in natural language to create or view notes, add or look up calendar events, or check the current weather for a city. The agent uses a ReAct-style loop to choose and call tools, then returns a response through a lightweight chat interface.

[Features](#features) · [Architecture](#architecture) · [Quick start](#quick-start) · [Configuration](#configuration) · [API](#api)

</div>

---

## About the project

ReAct Notion Planner Agent is a full-stack AI assistant built with Python, LangChain, LangGraph, FastAPI, and a small HTML/CSS/JavaScript chat frontend. It connects a language model to focused tools for Notion notes, a Notion calendar database, and current-weather lookup.

This project demonstrates how to connect an LLM to external services, expose the agent through an API, and package the application for local use with Docker Compose.

## Features

- **Natural-language chat:** Send everyday requests through the browser-based chat UI.
- **Notion notes:** List pending notes and add new notes to a Notion database.
- **Notion calendar:** View events for a date and create timed or all-day events.
- **Current weather:** Look up the current temperature for a city using Open-Meteo.
- **Tool-using agent:** The model can select and call the available tools instead of relying only on generated text.
- **FastAPI backend:** Includes a chat endpoint and health check.
- **Container-ready:** Run the app using the included Dockerfile and Compose configuration.

## Demo

The web interface is served by the FastAPI application at `http://localhost:8000` after startup.

<!-- Add a screenshot or short GIF here, for example:
![Planner chat interface](Docs/screenshot.png)
-->

## Architecture

![Application architecture](Docs/Architecture_diagram.png)

At a high level:

1. The browser sends the user's message to the FastAPI `/chat` endpoint.
2. The agent, initialized with the configured Groq chat model, decides whether a tool is needed.
3. The selected tool reads or writes to Notion, or fetches weather data from Open-Meteo.
4. The agent's response is returned to the browser and displayed in the chat.

## Tech stack

| Area | Technologies |
| --- | --- |
| Agent and orchestration | Python, LangChain, LangGraph, LangChain Groq integration |
| API | FastAPI, Uvicorn |
| Integrations | Notion API, Open-Meteo geocoding and forecast APIs |
| Frontend | HTML, CSS, JavaScript |
| Configuration | `python-dotenv` |
| Containerization | Docker, Docker Compose |

## Quick start

### Prerequisites

- Python 3.12 or newer
- A [Groq API key](https://console.groq.com/)
- A Notion integration with access to the notes and calendar databases you want to use
- Docker and Docker Compose (optional, for the container setup)

### 1. Clone the repository

```bash
git clone https://github.com/Dhingra93/ReAct_Notion_Agents.git
cd ReAct_Notion_Agents
```

### 2. Configure environment variables

Create a `.env` file in the project root (it is ignored by Git) and add the values described in [Configuration](#configuration).

```bash
# Create .env, then edit it with your credentials and database IDs
```

### 3. Install dependencies and run

```bash
python -m venv .venv

# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
# .venv\Scripts\Activate.ps1

pip install -r requirements.txt
python main.py
```

Open [http://localhost:8000](http://localhost:8000) in your browser.

### Run with Docker Compose

With a configured `.env` file in the repository root, run:

```bash
docker compose up --build
```

The app will be available at [http://localhost:8000](http://localhost:8000). To stop it, press `Ctrl+C`, or run `docker compose down` in another terminal.

## Configuration

Set these variables in `.env`:

| Variable | Required | Description |
| --- | --- | --- |
| `GROQ_API_KEY` | Yes | API key used by the Groq chat model. |
| `NOTION_API_KEY` | Yes | Notion integration token. |
| `NOTION_NOTES_DB_ID` | Yes | ID of the Notion notes database. |
| `NOTION_CALENDAR_DB_ID` | Yes | ID of the Notion calendar database. |

Example template (replace the placeholder values; never commit real credentials):

```dotenv
GROQ_API_KEY=your_groq_api_key
NOTION_API_KEY=your_notion_integration_token
NOTION_NOTES_DB_ID=your_notes_database_id
NOTION_CALENDAR_DB_ID=your_calendar_database_id
```

### Notion setup

1. Create a Notion integration and copy its internal integration token into `NOTION_API_KEY`.
2. Share both target databases with that integration.
3. Copy each database ID into the matching environment variable.
4. Ensure the notes database has a **Note** title property and a **Status** select property with a **Pending** option.
5. Ensure the calendar database has an **Event** title property and a **Date** date property.

The weather tool uses Open-Meteo endpoints and does not require an API key in this application.

## Example requests

- “Add a note to review the project proposal.”
- “What pending notes do I have?”
- “Schedule a team sync tomorrow at 14:30.”
- “What’s on my calendar for 2026-12-10?”
- “What’s the current weather in Toronto?”

Calendar dates use `YYYY-MM-DD`; event times use 24-hour `HH:MM`. The agent's system prompt uses Asia/Kolkata as its default timezone and Gurugram as its default city.

## API

### `POST /chat`

Send a message to the agent:

```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Add a note to review the project proposal."}'
```

Example response:

```json
{"response":"..."}
```

### `GET /health`

Returns a simple health status:

```bash
curl http://localhost:8000/health
```

Interactive API documentation is available at [http://localhost:8000/docs](http://localhost:8000/docs) while the app is running.

## Project structure

```text
.
├── agent/                 # Agent setup, model, tools, and system prompt
├── api/                   # FastAPI app and HTTP endpoints
├── Docs/                  # Architecture diagram and project documents
├── scripts/               # Helper scripts
├── static/                # Browser chat UI (HTML, CSS, JavaScript)
├── tools/                 # Notion notes, calendar, and weather integrations
├── utils/                 # Logging helpers
├── Dockerfile
├── docker-compose.yml
├── main.py                # Application entry point
└── requirements.txt
```

## Current scope

The current implementation supports adding and listing notes, adding and querying calendar events, and checking current weather. The API request model includes an optional `history` field, but the current `/chat` handler invokes the agent with the submitted message only; persistent or multi-turn server-side conversation memory is not implemented.

## Further reading

- [Architecture diagram](Docs/Architecture_diagram.png)
- [Assignments and quizzes](Docs/ASSIGNMENTS_AND_QUIZZES.md)
- [Project write-up](Docs/Notion%20ReAct%20Planner%20Agent%20-%20Google%20Docs.pdf)

## Security notes

- Keep `.env` out of version control; do not put API keys in source code, screenshots, or commits.
- Treat the Notion integration token as a secret and grant the integration access only to the databases it needs.

## License

No license file is currently included. If you intend others to use, modify, or distribute this project, consider adding a license.

---

<div align="center">

Built by [Dhingra93](https://github.com/Dhingra93)

</div>
