from __future__ import annotations

import argparse
import csv
import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path


PLACEHOLDER_RE = re.compile(
    r"(\{\[[^\]]+\]\}|\{[^{}]+\}|<[^>]+>|#\+y\d+#|#var[A-Za-z0-9_]+#|#resources\.[^#\s]+#|#text\.[A-Za-z0-9_.]+|#<style|\\n)"
)
CJK_TAG_RE = re.compile(r"<([^<>]*[\u3400-\u9fff][^<>]*)>")
PUNCT_MAP = str.maketrans(
    {
        "，": ",",
        "。": ".",
        "？": "?",
        "！": "!",
        "：": ":",
        "；": ";",
        "（": "(",
        "）": ")",
        "【": "[",
        "】": "]",
        "“": '"',
        "”": '"',
        "‘": "'",
        "’": "'",
        "、": "/",
        "—": "-",
        "–": "-",
        "·": ".",
        "…": "...",
    }
)


def find_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "_translation_work").exists() or (parent / "package_overlay").exists():
            return parent
    return here.parents[1]


def default_review_dir(root: Path) -> Path:
    if (root / "_translation_work").exists():
        return root / "_translation_work" / "review"
    return root / "review"


def find_glossary(root: Path) -> Path | None:
    candidates = [
        root / "glossary" / "terms.csv",
        root / "_translation_work" / "glossary" / "terms.csv",
        root / "_translation_work" / "publish" / "Legends-of-the-Round-Table_Chinese-Translation" / "glossary" / "terms.csv",
    ]
    for path in candidates:
        if path.exists():
            return path
    return None


def read_glossary(path: Path | None) -> str:
    if path is None:
        return ""
    rows = list(csv.DictReader(path.open("r", encoding="utf-8-sig", newline="")))
    lines = []
    for row in rows:
        source = (row.get("source") or "").strip()
        zh = (row.get("zh") or "").strip()
        note = (row.get("note") or "").strip()
        if source and zh:
            lines.append(f"- {source} => {zh}" + (f" ({note})" if note else ""))
    return "\n".join(lines)


def normalize(text: str) -> str:
    text = text.translate(PUNCT_MAP)
    text = CJK_TAG_RE.sub(lambda match: match.group(1).strip("/"), text)
    return text.strip()


def validate(source: str, suggestion: str) -> list[str]:
    problems: list[str] = []
    if not suggestion.strip():
        problems.append("empty")
    if PLACEHOLDER_RE.findall(source) != PLACEHOLDER_RE.findall(suggestion):
        problems.append("placeholder_mismatch")
    if CJK_TAG_RE.search(suggestion):
        problems.append("translated_rich_text_tag")
    if "口口" in suggestion or "□□" in suggestion or "\ufffd" in suggestion:
        problems.append("bad_glyph")
    return problems


def call_llm(base_url: str, api_key: str, model: str, source: str, current_zh: str, glossary: str, timeout: int) -> str:
    system = (
        "You are polishing a Simplified Chinese fan translation for the game Legends of the Round Table. "
        "Return only JSON with key suggestion. Preserve every placeholder, rich text tag, and literal \\n token exactly. "
        "Use half-width punctuation. Keep UI text concise. Translate in a medieval Arthurian tone without adding facts."
    )
    user = {
        "glossary": glossary,
        "source": source,
        "current_zh": current_zh,
        "task": "Rewrite current_zh into natural Simplified Chinese. Keep all placeholders/tags from source unchanged.",
    }
    payload = {
        "model": model,
        "temperature": 0.2,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": json.dumps(user, ensure_ascii=False)},
        ],
        "response_format": {"type": "json_object"},
    }
    request = urllib.request.Request(
        base_url.rstrip("/") + "/chat/completions",
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "LotRT-Translation-Review",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        data = json.loads(response.read().decode("utf-8"))
    content = data["choices"][0]["message"]["content"]
    parsed = json.loads(content)
    return str(parsed.get("suggestion") or "").strip()


def main() -> None:
    root = find_root()
    review_dir = default_review_dir(root)
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=review_dir / "llm_review_queue.csv")
    parser.add_argument("--output", type=Path, default=review_dir / "llm_suggestions.csv")
    parser.add_argument("--glossary", type=Path, default=find_glossary(root))
    parser.add_argument("--limit", type=int, default=50)
    parser.add_argument("--sleep", type=float, default=0.2)
    parser.add_argument("--timeout", type=int, default=60)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--base-url", default=os.environ.get("LLM_BASE_URL", "https://api.openai.com/v1"))
    parser.add_argument("--model", default=os.environ.get("LLM_MODEL", ""))
    args = parser.parse_args()

    api_key = os.environ.get("LLM_API_KEY") or os.environ.get("OPENAI_API_KEY") or ""
    if not args.dry_run and (not api_key or not args.model):
        raise SystemExit("Set LLM_API_KEY or OPENAI_API_KEY, and set LLM_MODEL. Use --dry-run to test file flow.")

    rows = list(csv.DictReader(args.input.open("r", encoding="utf-8-sig", newline="")))
    glossary = read_glossary(args.glossary)
    processed = 0
    out_rows: list[dict[str, str]] = []

    for row in rows:
        if processed >= args.limit:
            out_rows.append(row)
            continue
        if row.get("status") not in {"needs_llm", "retry", ""}:
            out_rows.append(row)
            continue
        source = row.get("source", "")
        current_zh = row.get("current_zh", "")
        try:
            if args.dry_run:
                suggestion = normalize(current_zh)
            else:
                suggestion = normalize(call_llm(args.base_url, api_key, args.model, source, current_zh, glossary, args.timeout))
            problems = validate(source, suggestion)
            row["suggested_zh"] = suggestion
            row["status"] = "needs_human" if problems else "llm_suggested"
            row["review_note"] = "; ".join(problems)
            processed += 1
            if args.sleep > 0:
                time.sleep(args.sleep)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, KeyError) as exc:
            row["status"] = "retry"
            row["review_note"] = str(exc)[:300]
            processed += 1
        out_rows.append(row)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = rows[0].keys() if rows else []
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(out_rows)

    print(f"Processed {processed} rows; wrote {args.output}")


if __name__ == "__main__":
    main()
