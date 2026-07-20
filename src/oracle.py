from __future__ import annotations
import json
from openai import OpenAI
from .config import OPENAI_API_KEY, OPENAI_MODEL

def extract_insights(chunks: list[str]) -> dict:
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY missing — see DIRECTIONS.md")
    client = OpenAI(api_key=OPENAI_API_KEY)
    merged = {"decisions": [], "risks": [], "actions": [], "open_questions": [], "summary": ""}
    for idx, ch in enumerate(chunks):
        prompt = (
            "Extract insights as JSON with keys: decisions, risks, actions, open_questions (all lists of strings), "
            "summary (string).\n\n" + ch
        )
        resp = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are HelixOracle InsightExtractor."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.1,
            response_format={"type": "json_object"},
        )
        part = json.loads(resp.choices[0].message.content or "{}")
        for key in ("decisions", "risks", "actions", "open_questions"):
            merged[key].extend(part.get(key) or [])
        if idx == 0:
            merged["summary"] = part.get("summary") or ""
    # dedupe lists
    for key in ("decisions", "risks", "actions", "open_questions"):
        merged[key] = list(dict.fromkeys(merged[key]))
    return merged
