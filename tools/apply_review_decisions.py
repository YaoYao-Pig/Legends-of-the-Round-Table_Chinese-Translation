from __future__ import annotations

import argparse
import csv
from collections import OrderedDict
from pathlib import Path


APPROVED = {"approved", "approve", "accepted", "accept", "done"}


def find_root() -> Path:
    here = Path(__file__).resolve()
    for parent in here.parents:
        if (parent / "BepInEx" / "Translation").exists() or (parent / "package_overlay").exists():
            return parent
    return here.parents[1]


def default_text_dir(root: Path) -> Path:
    direct = root / "BepInEx" / "Translation" / "zh-CN" / "Text"
    if direct.exists():
        return direct
    return root / "package_overlay" / "BepInEx" / "Translation" / "zh-CN" / "Text"


def default_review_dir(root: Path) -> Path:
    if (root / "_translation_work").exists():
        return root / "_translation_work" / "review"
    return root / "review"


def split_xunity_line(line: str) -> tuple[str, str] | None:
    if not line.strip() or line.lstrip().startswith("#"):
        return None
    escaped = False
    for index, char in enumerate(line):
        if char == "\\" and not escaped:
            escaped = True
            continue
        if char == "=" and not escaped:
            return line[:index].replace("\\=", "="), line[index + 1 :].rstrip("\n").replace("\\=", "=")
        escaped = False
    return None


def escape_xunity(value: str) -> str:
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    value = value.replace("\n", "\\n")
    return value.replace("=", "\\=")


def load_manual(path: Path) -> OrderedDict[str, str]:
    entries: OrderedDict[str, str] = OrderedDict()
    if not path.exists():
        return entries
    with path.open("r", encoding="utf-8-sig") as handle:
        for line in handle:
            parsed = split_xunity_line(line)
            if parsed is not None:
                entries[parsed[0]] = parsed[1]
    return entries


def main() -> None:
    root = find_root()
    review_dir = default_review_dir(root)
    text_dir = default_text_dir(root)
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, default=review_dir / "llm_suggestions.csv")
    parser.add_argument("--manual", type=Path, default=text_dir / "_ManualFixes.txt")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    rows = list(csv.DictReader(args.input.open("r", encoding="utf-8-sig", newline="")))
    entries = load_manual(args.manual)
    applied = 0
    for row in rows:
        status = (row.get("status") or "").strip().lower()
        approved_zh = (row.get("approved_zh") or "").strip()
        suggestion = approved_zh or (row.get("suggested_zh") or "").strip()
        source = (row.get("source") or "").strip()
        if not source or not suggestion:
            continue
        if status not in APPROVED and not approved_zh:
            continue
        entries[source] = suggestion
        applied += 1

    if not args.dry_run:
        args.manual.parent.mkdir(parents=True, exist_ok=True)
        with args.manual.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write("# High-priority fixes for split drop caps, menu terms, and reviewed translations.\n")
            for source, zh in entries.items():
                handle.write(f"{escape_xunity(source)}={escape_xunity(zh)}\n")

    print(f"{'Would apply' if args.dry_run else 'Applied'} {applied} reviewed entries to {args.manual}")


if __name__ == "__main__":
    main()
