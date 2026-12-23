#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["tiktoken>=0.9", "tokenizers==0.21.4", "huggingface_hub<1"]
# ///
"""How many tokens the same text costs in eight LLM tokenizers.

  uv run token_tax.py count prompt.en.md prompt.de.md   tokens per file; with two files, also the second over the first
  uv run token_tax.py fetch                             the EU AI Act in its 24 official languages, into texts/
  uv run token_tax.py study                             counts texts/*.txt into languages.csv
  uv run token_tax.py table data/languages.csv          the README table: every tokenizer with its own English count as 1

Claude's tokenizer is not public. Set ANTHROPIC_API_KEY and the script asks Anthropic's count_tokens endpoint, which is
free. Without the key, the Claude column stays empty. CLAUDE_MODEL picks another model.
"""
from __future__ import annotations

import csv
import html
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

TOKENIZERS = {
    "openai": "tiktoken:o200k_base",
    "google": "google/gemma-4-31B-it",
    "mistral": "mistralai/Mistral-Large-4-1T-A52B",
    "meta": "meta-models/Muse-Glimmer-1.5-30B",
    "deepseek": "deepseek-ai/DeepSeek-V4.1-Flash",
    "zai": "zai-org/GLM-5.3",
    "qwen": "Qwen/Qwen3-1.7B-Base",
}
COLUMNS = (*TOKENIZERS, "claude")
CLAUDE_URL = os.environ.get("ANTHROPIC_BASE_URL", "https://api.anthropic.com") + "/v1/messages/count_tokens"
CLAUDE_MODEL = os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5")
BLOCK = 20_000  # words per Claude request, as in the study
LANGUAGES = {
    "en": ("English", "eng"), "sv": ("Swedish", "swe"), "da": ("Danish", "dan"), "nl": ("Dutch", "nld"), "de": ("German", "deu"),
    "fr": ("French", "fra"), "es": ("Spanish", "spa"), "it": ("Italian", "ita"), "pt": ("Portuguese", "por"), "ro": ("Romanian", "ron"),
    "pl": ("Polish", "pol"), "cs": ("Czech", "ces"), "sk": ("Slovak", "slk"), "sl": ("Slovenian", "slv"), "hr": ("Croatian", "hrv"),
    "bg": ("Bulgarian", "bul"), "el": ("Greek", "ell"), "hu": ("Hungarian", "hun"), "fi": ("Finnish", "fin"), "et": ("Estonian", "est"),
    "lv": ("Latvian", "lav"), "lt": ("Lithuanian", "lit"), "mt": ("Maltese", "mlt"), "ga": ("Irish", "gle"),
}


def open_counters() -> dict:
    """One counting function per public tokenizer. The files are downloaded once and cached."""
    import tiktoken
    from huggingface_hub import hf_hub_download
    from tokenizers import Tokenizer

    def from_hub(repo: str):
        tokenizer = Tokenizer.from_file(hf_hub_download(repo, "tokenizer.json"))
        return lambda text: len(tokenizer.encode(text, add_special_tokens=False).ids)

    encoding = tiktoken.get_encoding(TOKENIZERS["openai"].split(":")[1])
    counters = {"openai": lambda text: len(encoding.encode(text, disallowed_special=()))}
    return counters | {name: from_hub(repo) for name, repo in TOKENIZERS.items() if name != "openai"}


def ask_claude(text: str) -> int:
    request = urllib.request.Request(CLAUDE_URL, json.dumps({"model": CLAUDE_MODEL, "messages": [{"role": "user", "content": text}]}).encode(), {
        "content-type": "application/json", "x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.load(response)["input_tokens"]


def claude_counter():
    """Tokens of the text alone: what the request reports, minus what an empty message already costs."""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        return None
    overhead = ask_claude("a") - 1

    def count(text: str) -> int:
        words = text.split(" ")
        return sum(ask_claude(" ".join(words[i:i + BLOCK])) - overhead for i in range(0, len(words), BLOCK))

    return count


def count_all(texts: dict[str, str]) -> dict[str, dict[str, int | None]]:
    counters = open_counters() | {"claude": claude_counter()}
    return {name: {k: counters[k](text) if counters[k] else None for k in COLUMNS} for name, text in texts.items()}


def count(files: list[str]) -> None:
    texts = {name: (sys.stdin.read() if name == "-" else Path(name).read_text(encoding="utf-8")) for name in files}
    counts = count_all(texts)
    width = max(len("second / first"), *map(len, files))
    print(" " * width, *(f"{k:>9}" for k in COLUMNS))
    for name in files:
        print(f"{name:<{width}}", *(f"{'-' if n is None else format(n, ','):>9}" for n in counts[name].values()))
    if len(files) == 2:
        first, second = (counts[name] for name in files)
        print(f"{'second / first':<{width}}", *(f"{format(second[k] / first[k], '.2f') if first[k] else '-':>9}" for k in COLUMNS))


def ai_act(iso: str) -> str:
    """Regulation (EU) 2024/1689 from the EU Publications Office: tags out, whitespace collapsed."""
    request = urllib.request.Request("http://publications.europa.eu/resource/celex/32024R1689",
                                     headers={"Accept": "application/xhtml+xml", "Accept-Language": iso})
    with urllib.request.urlopen(request, timeout=120) as response:
        page = response.read().decode("utf-8")
    page = re.sub(r"<(script|style|svg|strike|s)\b.*?</\1>", " ", page, flags=re.S | re.I)
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", page)).split())


def fetch() -> None:
    Path("texts").mkdir(exist_ok=True)
    for code, (name, iso) in LANGUAGES.items():
        text = ai_act(iso)
        Path("texts", f"{code}.txt").write_text(text, encoding="utf-8")
        print(f"{name}: {len(text.split()):,} words")


def study() -> None:
    texts = {code: Path("texts", f"{code}.txt").read_text(encoding="utf-8") for code in LANGUAGES if Path("texts", f"{code}.txt").exists()}
    if not texts:
        sys.exit("texts/ is empty: run fetch first")
    counts = count_all(texts)
    with open("languages.csv", "w", encoding="utf-8", newline="") as file:
        rows = csv.writer(file)
        rows.writerow(["code", "language", "words", "characters", *COLUMNS])
        for code, text in texts.items():
            rows.writerow([code, LANGUAGES[code][0], len(text.split()), len(text), *("" if n is None else n for n in counts[code].values())])
    print("wrote languages.csv")


def table(path: str) -> None:
    with open(path, encoding="utf-8-sig") as file:
        rows = {row["code"]: row for row in csv.DictReader(file)}
    tokens = {code: {k: int(row[k]) for k in COLUMNS} for code, row in rows.items()}
    print("| Language | OpenAI | Google | Mistral | Meta | DeepSeek | Z.ai | Qwen | Claude | Claude / OpenAI |\n|" + "---|" * 10)
    for code in sorted(tokens, key=lambda c: -tokens[c]["claude"] / tokens[c]["openai"]):
        ratios = (f"{tokens[code][k] / tokens['en'][k]:.2f}" for k in COLUMNS)
        print(f"| {rows[code]['language']} | {' | '.join(ratios)} | **{tokens[code]['claude'] / tokens[code]['openai']:.2f}×** |")


if __name__ == "__main__":
    command, arguments = (sys.argv[1] if len(sys.argv) > 1 else ""), sys.argv[2:]
    if command == "count" and arguments:
        count(arguments)
    elif command == "table" and len(arguments) == 1:
        table(arguments[0])
    elif command in ("fetch", "study") and not arguments:
        {"fetch": fetch, "study": study}[command]()
    else:
        sys.exit(__doc__)
