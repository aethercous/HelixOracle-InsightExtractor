# Directions — HelixOracle-InsightExtractor

## What this is
Document insight oracle. Reads `.txt`, `.md`, or `.pdf`, chunks text, and extracts decisions, risks, action items, and open questions via LLM.

## Setup
1. `python -m venv .venv && source .venv/bin/activate`
2. `pip install -r requirements.txt`
3. `cp .env.example .env` → `OPENAI_API_KEY`

## Run
```bash
python -m src.main extract path/to/notes.md
python -m src.main extract path/to/report.pdf --out output/insights.json
```

## API keys
| Variable | Required | Source |
|----------|----------|--------|
| OPENAI_API_KEY | Yes | https://platform.openai.com/api-keys |
