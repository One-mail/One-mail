# OneMail Python AI Service (`ai-service`)

## Purpose

`ai-service` is the Python runtime foundation for OneMail's AI capabilities, including future LLM integration, email intelligence, RAG pipelines, LangChain/LangGraph workflows, and MCP integrations.

At this foundation stage, only the environment, pinned baseline dependencies, configuration template, and smoke tests are established—no LLM calls, HTTP endpoints, or agent workflows are implemented yet.

## System Boundaries

OneMail separates web/data ownership from AI processing:

- **Next.js (`one-mail` TypeScript / Prisma / Neon PostgreSQL)** retains authentication, authorization, Gmail ingestion, and database ownership.
- **Python (`ai-service`)** handles AI intelligence workloads (model orchestration, structured extraction, retrieval, and agentic reasoning).

## Directory Layout: Production vs. Examples

- `app/`: Production Python package for OneMail's AI service. All deployable modules, schemas, and service logic belong here.
- `examples/`: Standalone demonstration scripts, prototypes, and learning experiments. Code in `examples/` is non-production and is never imported by `app/` or `tests/`.
- `tests/`: Automated `pytest` test suite verifying environment integrity and future AI components.

## Python Version Requirement

- **Required version:** Python `3.14.6` (current development setup).
- Verify inside the activated virtual environment:

```powershell
python --version
```

## Virtual Environment Setup

Run all commands below from the `ai-service/` directory.

### Create Virtual Environment

Windows PowerShell or Git Bash:

```bash
python -m venv .venv
```

### Activate Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Windows Git Bash:**

```bash
source .venv/Scripts/activate
```

## Dependency Installation

With `.venv` activated:

Install runtime dependencies:

```bash
python -m pip install -r requirements.txt
```

Install development and test dependencies (includes runtime dependencies):

```bash
python -m pip install -r requirements-dev.txt
```

Verify dependency compatibility:

```bash
python -m pip check
```

## Environment Variables

Create a local `.env` file from `.env.example` (never commit `.env` or real credentials):

- `GEMINI_API_KEY`: Secret API key for Google Gemini access. Keep local only; ignored by Git.
- `GEMINI_MODEL`: Identifier for the Gemini model to target in future AI workflows.

Only `.env.example` (with empty placeholder values) is tracked in version control.

## Running Tests

With `.venv` activated and `ai-service/` as the working directory:

```bash
python -m pytest -v
```

The initial smoke tests in `tests/test_environment.py` run completely offline without API keys, network access, database connections, or live LLM calls.
