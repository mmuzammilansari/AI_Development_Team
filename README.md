
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0B1120,50:4338CA,100:2563EB&height=220&section=header&text=AI%20Development%20Team&fontSize=42&fontColor=FFFFFF&animation=fadeIn&fontAlignY=38&desc=Multi-Agent%20Software%20Development%20Platform&descAlignY=60&descSize=17" width="100%" />

[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Next.js](https://img.shields.io/badge/Next.js-000000?style=for-the-badge&logo=nextdotjs&logoColor=white)](https://nextjs.org)
[![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)](https://langchain-ai.github.io/langgraph/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://postgresql.org)

<br/>

**An intelligent team of AI agents that collaborates to plan, develop, review, and deliver Python software projects.**

*Describe your idea. Watch AI agents collaborate. Download your project.*

<br/>

[![GitHub Stars](https://img.shields.io/github/stars/mmuzammilansari/AI_Development_Team?style=flat-square&color=F5C542)](https://github.com/mmuzammilansari/AI_Development_Team/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/mmuzammilansari/AI_Development_Team?style=flat-square&color=6366F1)](https://github.com/mmuzammilansari/AI_Development_Team/network/members)
[![Last Commit](https://img.shields.io/github/last-commit/mmuzammilansari/AI_Development_Team?style=flat-square&color=10B981)](https://github.com/mmuzammilansari/AI_Development_Team/commits)
[![Repository Size](https://img.shields.io/github/repo-size/mmuzammilansari/AI_Development_Team?style=flat-square&color=3B82F6)](https://github.com/mmuzammilansari/AI_Development_Team)

<br/>

[Overview](#-overview) •
[Features](#-core-capabilities) •
[Architecture](#-system-architecture) •
[Tech Stack](#-technology-stack) •
[Installation](#-getting-started) •
[API](#-api-reference)

</div>

## Live Links

- **Frontend:** [https://ai-agent-loop.vercel.app/](https://ai-agent-loop.vercel.app/)
- **Backend API:** [https://aidevelopmentteam-production.up.railway.app/](https://aidevelopmentteam-production.up.railway.app/) (Swagger docs at `/docs`)

---

## 🌐 Overview

Software development involves more than generating code. It requires understanding requirements, planning an implementation, writing maintainable software, and reviewing the result.

**AI Development Team** explores how these responsibilities can be distributed across specialized AI agents working together under a centralized supervisor.

Instead of relying on a single AI assistant, the platform simulates a collaborative development team, where each agent has a dedicated responsibility, controlled tools, and a clearly defined role in the development lifecycle.

Users can submit natural-language requirements, monitor agent activity in real time, inspect generated files, request revisions, and export the resulting project.

> This project demonstrates practical multi-agent orchestration, structured software generation, real-time communication, and persistent project versioning.

---

## ⚡ Core Capabilities

<table>
<tr>
<td width="50%" valign="top">

### 🧠 Intelligent Orchestration

A centralized supervisor coordinates specialized agents, manages development stages, and determines when the workflow should finish.

</td>
<td width="50%" valign="top">

### 📋 Requirements & Planning

A dedicated planning agent transforms natural-language requirements into structured implementation plans and acceptance criteria.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 💻 AI-Powered Development

The developer agent generates and revises Python source files through controlled file-management tools.

</td>
<td width="50%" valign="top">

### 🔍 Independent Code Review

A separate reviewer evaluates generated source code against project requirements and requests improvements when necessary.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### ⚡ Real-Time Agent Activity

Server-Sent Events stream agent progress and tool activity to the frontend as the development workflow executes.

</td>
<td width="50%" valign="top">

### 🗂️ Project Versioning

PostgreSQL preserves development runs as immutable snapshots, allowing users to revisit and revise earlier results.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### 📚 Documentation Intelligence

Context7 MCP and optional Tavily integration provide agents with access to external technical documentation and search capabilities.

</td>
<td width="50%" valign="top">

### 📦 Project Export

Generated source files can be inspected and downloaded together as a ZIP archive.

</td>
</tr>
</table>

---

## 🤖 Meet the AI Team

<div align="center">

| Agent | Responsibility | Access |
|:---:|:---|:---|
| 🎯 **Supervisor** | Workflow coordination and decision-making | Agent routing |
| 📐 **Planner** | Requirement analysis and implementation planning | File reading, documentation, search |
| 👨‍💻 **Developer** | Source-code generation and revisions | File reading, writing, documentation |
| 🔍 **Reviewer** | Requirement compliance and code inspection | Read-only file access |

</div>

Each agent operates with a focused prompt and a limited set of tools, creating a separation of responsibilities similar to a traditional software development team.

---

## 🏗️ System Architecture

### High-Level Design

```mermaid
flowchart TB

    USER["👤 User"]

    subgraph CLIENT["Presentation Layer"]
        UI["Next.js Web Application"]
        PROXY["Server-Side API Proxy"]
        UI --> PROXY
    end

    subgraph SERVER["Application Layer"]
        API["FastAPI REST API"]
        SERVICE["Development Service"]
        API --> SERVICE
    end

    subgraph AGENTS["Multi-Agent Intelligence"]
        SUP["🎯 Supervisor"]
        PLAN["📐 Planner"]
        DEV["💻 Developer"]
        REV["🔍 Reviewer"]

        SUP --> PLAN
        SUP --> DEV
        SUP --> REV

        PLAN --> SUP
        DEV --> SUP
        REV --> SUP
    end

    subgraph INTEGRATIONS["External Intelligence"]
        GROQ["Groq LLM"]
        MCP["Context7 MCP"]
        SEARCH["Tavily Search"]
        TRACE["Langfuse"]
    end

    subgraph STORAGE["Persistence Layer"]
        FILES["In-Memory Project Files"]
        DB[("PostgreSQL")]
    end

    USER --> UI
    PROXY <-->|REST / SSE| API
    SERVICE --> SUP
    SUP --> GROQ
    PLAN --> GROQ
    DEV --> GROQ
    REV --> GROQ
    PLAN -.-> MCP
    DEV -.-> MCP
    PLAN -.-> SEARCH
    DEV --> FILES
    REV --> FILES
    SERVICE --> DB
    SERVICE -.-> TRACE

    classDef frontend fill:#2563EB,color:#FFFFFF,stroke:#60A5FA
    classDef backend fill:#0F766E,color:#FFFFFF,stroke:#2DD4BF
    classDef agent fill:#4338CA,color:#FFFFFF,stroke:#818CF8
    classDef external fill:#334155,color:#FFFFFF,stroke:#64748B
    classDef storage fill:#B45309,color:#FFFFFF,stroke:#FBBF24

    class UI,PROXY frontend
    class API,SERVICE backend
    class SUP,PLAN,DEV,REV agent
    class GROQ,MCP,SEARCH,TRACE external
    class FILES,DB storage
```

### Architectural Principles

| Principle | Implementation |
|---|---|
| Separation of concerns | Dedicated frontend, backend, agent, and persistence layers |
| Controlled agent access | Role-specific tools and restricted file operations |
| Real-time communication | Server-Sent Events for workflow progress |
| Persistent versioning | Immutable development-run snapshots |
| Observability | Langfuse tracing for agent and model activity |
| Backend isolation | Server-side proxy keeps backend credentials away from browser code |

---

## 🔄 Development Lifecycle

```mermaid
flowchart TD

    START(["Submit Project Requirements"])
    PLAN["Analyze Requirements & Create Plan"]
    DEVELOP["Generate or Revise Source Code"]
    REVIEW{"Reviewer Assessment"}
    LIMIT{"Developer Pass Limit Reached?"}
    SAVE["Save Final Run & Review Status"]
    EXPORT(["Inspect Files / Download ZIP"])

    START --> PLAN
    PLAN --> DEVELOP
    DEVELOP --> REVIEW

    REVIEW -->|Approved| SAVE
    REVIEW -->|Changes Required| LIMIT

    LIMIT -->|No| DEVELOP
    LIMIT -->|Yes| SAVE

    SAVE --> EXPORT

    classDef start fill:#2563EB,color:#FFFFFF,stroke:#60A5FA
    classDef process fill:#4338CA,color:#FFFFFF,stroke:#818CF8
    classDef decision fill:#B45309,color:#FFFFFF,stroke:#FBBF24
    classDef success fill:#047857,color:#FFFFFF,stroke:#34D399

    class START start
    class PLAN,DEVELOP process
    class REVIEW,LIMIT decision
    class SAVE,EXPORT success
```

The review cycle allows up to three developer passes. If the reviewer does not approve the result within this limit, the run is saved with its actual review status.

---

## 🎯 Example Use Cases

| User Request | Expected Project Output |
|---|---|
| Build a command-line expense tracker | Python expense-management application |
| Create a student record management program | Structured Python modules for student records |
| Develop a CSV data analysis utility | CSV processing and reporting scripts |
| Build a simple calculator | Python calculator with input handling |
| Revise an existing generated project | Updated files saved as a new development run |

### Example Prompt

```text
Build a Python command-line expense tracker.

Requirements:
- Add and categorize expenses.
- Store records locally.
- Calculate monthly totals.
- Display a category-wise spending summary.
- Validate user input.
- Organize the code into reusable modules.
```

The platform translates the request into a development plan, generated source files, and a review report.

---

## 🛠️ Technology Stack

<table>
<tr>
<td width="50%" valign="top">

### Frontend

<img src="https://skillicons.dev/icons?i=nextjs,react,ts,nodejs" />

- Next.js
- React
- TypeScript
- Server-Sent Events
- Browser Local Storage

</td>
<td width="50%" valign="top">

### Backend

<img src="https://skillicons.dev/icons?i=python,fastapi,postgres" />

- Python
- FastAPI
- PostgreSQL
- REST APIs
- API Key Authentication

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Artificial Intelligence

![LangGraph](https://img.shields.io/badge/LangGraph-1C3C3C?style=flat-square)
![Groq](https://img.shields.io/badge/Groq-F55036?style=flat-square)

- Multi-agent orchestration
- Supervisor architecture
- LLM tool calling
- Groq inference

</td>
<td width="50%" valign="top">

### Integrations

![Context7](https://img.shields.io/badge/Context7-MCP-6366F1?style=flat-square)
![Langfuse](https://img.shields.io/badge/Langfuse-Observability-8B5CF6?style=flat-square)

- Context7 MCP
- Tavily Search
- Langfuse Tracing
- uv Package Management

</td>
</tr>
</table>

---

## 📂 Project Structure

<details open>
<summary><b>Backend architecture</b></summary>

<br/>

```text
Backend/
├── core/
│   ├── database/
│   │   └── postgres.py
│   └── mcp.py
│
├── middlewares/
│   └── authenticate.py
│
├── modules/
│   └── ai_team/
│       ├── graph.py
│       ├── router.py
│       ├── schema.py
│       ├── service.py
│       └── tools.py
│
├── main.py
└── pyproject.toml
```

| Module | Responsibility |
|---|---|
| `graph.py` | Agent definitions, model configuration, supervisor |
| `tools.py` | Controlled project file operations and web search |
| `service.py` | Run execution, streaming, persistence, ZIP export |
| `router.py` | API endpoints |
| `schema.py` | Request validation |
| `postgres.py` | Database connection and run persistence |
| `mcp.py` | Context7 integration |

</details>

<details>
<summary><b>Frontend architecture</b></summary>

<br/>

```text
Frontend/
└── src/
    ├── app/
    │   └── api/
    │       └── team/
    ├── components/
    ├── hooks/
    │   └── use-runs.ts
    └── lib/
        ├── api.ts
        ├── backend.ts
        ├── contracts.ts
        └── storage.ts
```

The frontend manages user requests, streaming events, project files, run history, and revision workflows.

</details>

---

## 🗄️ Data Architecture

```mermaid
erDiagram
    RUNS {
        uuid id PK
        uuid parent_id FK
        text message
        text answer
        text plan
        text review
        boolean approved
        integer attempts
        jsonb files
        timestamp created_at
    }

    RUNS o|--o{ RUNS : "revision history"
```

Each development run stores:

- Original user requirements.
- Implementation plan.
- Generated source files.
- Reviewer feedback.
- Approval status.
- Number of development attempts.
- Reference to the previous version.

This snapshot-based architecture preserves earlier results when a project is revised.

---

## 🔌 API Reference

| Method | Endpoint | Description |
|:---:|---|---|
| `POST` | `/api/team/chat` | Execute a development run |
| `POST` | `/api/team/chat/stream` | Execute with real-time streaming |
| `GET` | `/api/team/runs/{id}` | Retrieve a saved run |
| `GET` | `/api/team/runs/{id}/download` | Download project files |

### Create a Development Run

```http
POST /api/team/chat
Content-Type: application/json
X-API-KEY: YOUR_API_KEY
```

```json
{
  "message": "Build a Python expense tracker",
  "parent_id": null
}
```

<details>
<summary><b>Example response</b></summary>

<br/>

```json
{
  "id": "run-uuid",
  "parent_id": null,
  "message": "Build a Python expense tracker",
  "created_at": "2026-01-01T00:00:00",
  "result": {
    "answer": "Generated an expense tracker.",
    "plan": "Implement expense management modules.",
    "files": {
      "main.py": "# Generated Python source"
    },
    "review": "APPROVED",
    "approved": true,
    "attempts": 1
  }
}
```

*Illustrative response, not a recorded execution result.*

</details>

### Streaming Events

| Event | Description |
|---|---|
| `agent` | Agent started or completed its task |
| `tool` | An agent invoked a tool |
| `done` | Development run completed |
| `error` | Workflow execution encountered an error |

Interactive API documentation:

```text
http://localhost:8000/docs
```

---

## 🚀 Getting Started

### Prerequisites

| Requirement | Purpose |
|---|---|
| Python 3.11+ | Backend runtime |
| Node.js 22.17+ | Frontend and MCP runtime |
| uv | Python dependency management |
| PostgreSQL | Persistent development runs |
| Groq API Key | LLM inference |

### Step 01 — Clone the Repository

```bash
git clone https://github.com/mmuzammilansari/AI_Development_Team.git

cd AI_Development_Team
```

### Step 02 — Configure the Backend

```bash
cd Backend

uv sync
```

Create a `.env` file inside `Backend/`.

```dotenv
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@localhost:5432/DBNAME

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b

AUTHENTICATED_KEY=your_secure_api_key

# Optional integrations
TAVILY_API_KEY=
LANGFUSE_PUBLIC_KEY=
LANGFUSE_SECRET_KEY=
LANGFUSE_BASE_URL=
```

Start the backend:

```bash
uv run --env-file .env fastapi dev main.py
```

### Step 03 — Configure the Frontend

Open a separate terminal from the repository root.

```bash
cd Frontend

npm install
```

Create `.env.local`:

```dotenv
BACKEND_URL=http://localhost:8000
BACKEND_API_KEY=your_secure_api_key
```

The frontend API key must match the backend's `AUTHENTICATED_KEY`.

```bash
npm run dev
```

### Step 04 — Open the Application

| Service | URL |
|---|---|
| 🌐 Frontend | http://localhost:3000 |
| ⚙️ Backend | http://localhost:8000 |
| 📘 Swagger API | http://localhost:8000/docs |

---

## 🧪 Development Checks

Run the following inside the frontend directory:

```bash
npm run lint
npm run typecheck
npm run build
npm test
```

These commands validate code quality, TypeScript compatibility, application builds, and available frontend tests.

---

## 🔐 Security & Design Constraints

- Backend requests are protected using API key authentication.
- Backend credentials remain on the server-side proxy.
- Agent-generated files are stored in memory during execution.
- File-writing tools reject absolute paths and path traversal.
- Each run supports up to 10 generated files.
- Individual files are limited to 30,000 characters.

> [!IMPORTANT]
> Generated code is reviewed through static inspection by the reviewer agent. The platform does not execute generated programs or verify their runtime behavior.

The current implementation uses a shared API key rather than individual user accounts and does not provide per-user run ownership.

---

## 🔭 Future Development

Potential extensions to the current architecture:

- [ ] Sandboxed code execution
- [ ] Automated unit-test generation and execution
- [ ] Multi-language project generation
- [ ] User authentication and workspace isolation
- [ ] GitHub repository integration
- [ ] Project dashboard with searchable run history
- [ ] Human-in-the-loop approval workflows
- [ ] Agent performance and token-usage dashboards

---

## 🔗 Related Project

| Repository | Description |
|---|---|
| [Xanders AI Agent](https://github.com/mmuzammilansari/Xanders_ai_agent) | Supervisor-based conversational AI for restaurant customer support |

Both projects explore specialized AI agents, tool-based reasoning, and practical multi-agent system design.

---

## 👨‍💻 Developer

<div align="center">

<a href="https://github.com/mmuzammilansari">
<img src="https://github.com/mmuzammilansari.png?size=120" width="100" />
</a>

### Muhammad Muzammil Ansari

*Artificial Intelligence • Software Engineering • Multi-Agent Systems*

[![GitHub](https://img.shields.io/badge/GitHub-mmuzammilansari-181717?style=for-the-badge&logo=github)](https://github.com/mmuzammilansari)

</div>

---

<div align="center">

**One idea. Multiple intelligent agents. A collaborative development workflow.**

If you find this project interesting, consider giving it a ⭐.

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:2563EB,50:4338CA,100:0B1120&height=100&section=footer" width="100%" />

</div>
