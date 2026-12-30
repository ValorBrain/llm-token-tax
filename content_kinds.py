#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["tiktoken>=0.9", "tokenizers==0.21.4", "huggingface_hub<1"]
# ///
"""Token counts for code, JSON, ids, tool output, 11 more languages in two texts each and four hostile strings, checked against data/content-kinds.csv.

  uv run content_kinds.py          counts every sample again and lists what differs from the published file
  uv run content_kinds.py table    characters per token for each sample, from the published file; counts nothing

Most samples are in samples/. Four are source files of other projects, so the script downloads them at a fixed commit.
Every sample is compared with its SHA-256 before it is counted.

Without ANTHROPIC_API_KEY the Claude column is not checked. With the key, the samples go to Anthropic's count_tokens
endpoint, and a difference of up to 1% passes: we read the published counts from billed input tokens, not from there.
"""
from __future__ import annotations

import csv
import hashlib
import sys
import urllib.request
from pathlib import Path

import token_tax

HERE = Path(__file__).parent
PUBLISHED = HERE / "data" / "content-kinds.csv"
RAW = "https://raw.githubusercontent.com/"
CLAUDE_TOLERANCE = 0.01


def sample(row: dict[str, str]) -> str:
    """The exact text that was counted. The TypeScript file is cut at the published number of characters."""
    if row["source"].startswith(RAW):
        with urllib.request.urlopen(row["source"], timeout=60) as response:
            text = response.read().decode("utf-8")[:int(row["characters"])]
    else:
        text = (HERE / "samples" / f"{row['id']}.txt").read_bytes().decode("utf-8")
    if hashlib.sha256(text.encode()).hexdigest() != row["sha256"]:
        sys.exit(f"{row['id']}: this is not the text we counted (SHA-256 differs)")
    return text


def counters() -> dict:
    import tiktoken

    cl100k = tiktoken.get_encoding("cl100k_base")
    return token_tax.open_counters() | {"openai_cl100k": lambda text: len(cl100k.encode(text, disallowed_special=()))}


def check(rows: list[dict[str, str]]) -> None:
    count, claude = counters(), token_tax.claude_counter()
    different = 0
    for row in rows:
        text = sample(row)
        found = {name: (counter(text), 0) for name, counter in count.items()}
        if claude:
            found["claude"] = (claude(text), int(row["claude"]) * CLAUDE_TOLERANCE)
        for name, (tokens, tolerance) in found.items():
            if abs(tokens - int(row[name])) > tolerance:
                different += 1
                print(f"{row['id']}, {name}: published {int(row[name]):,}, counted {tokens:,}")
    print(f"{len(rows)} samples, {different} counts differ" + ("" if claude else ". Claude not checked: ANTHROPIC_API_KEY is not set"))
    sys.exit(1 if different else 0)


def table(rows: list[dict[str, str]]) -> None:
    print("| Sample | Claude | OpenAI `o200k_base` | Claude tokens per UTF-8 byte |\n|---|---|---|---|")
    for row in rows:
        characters, size, claude, openai = (int(row[k]) for k in ("characters", "utf8_bytes", "claude", "openai"))
        print(f"| {row['sample']} | {characters / claude:.2f} | {characters / openai:.2f} | {claude / size:.2f} |")


if __name__ == "__main__":
    with open(PUBLISHED, encoding="utf-8") as file:
        published = list(csv.DictReader(file))
    if sys.argv[1:] == ["table"]:
        table(published)
    elif not sys.argv[1:]:
        check(published)
    else:
        sys.exit(__doc__)
