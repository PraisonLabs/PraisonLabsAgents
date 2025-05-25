"""Structured output parsing for agents."""

import json
from typing import Type
from dataclasses import dataclass

def parse_json_output(raw: str) -> dict:
    # try to extract JSON from markdown code blocks
    if '```json' in raw:
        start = raw.index('```json') + 7
        end = raw.index('```', start)
        raw = raw[start:end]
    return json.loads(raw.strip())
