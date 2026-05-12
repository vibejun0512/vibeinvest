# VibeInvest Backend

Investment automation service backend built with FastAPI and `uv`.

## Setup

1. Install `uv` if you haven't: https://github.com/astral-sh/uv
2. Install dependencies:
   ```bash
   uv sync
   ```
3. Copy `.env.example` to `.env` and fill in your API keys:
   ```bash
   cp .env.example .env
   ```

## Running the Server

```bash
uv run uvicorn app.main:app --reload
```

## Structure

- `app/`: FastAPI application and routes.
- `collector/`: Data collection logic (DART, KRX).
- `services/`: Strategy and scoring logic.
- `models/`: Database models.
- `core/`: Configuration and security.
