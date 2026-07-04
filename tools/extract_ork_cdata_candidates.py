from __future__ import annotations

import argparse
import csv
import re
from collections import Counter
from pathlib import Path

import UnityPy


TAGS = ("name", "text", "description")
SKIP_PREFIXES = (
    "ORKFramework.",
    "ReferenceAssetSource",
    "UnityEngine.",
    "Assets/",
    "Guid:",
)


def get_ork_project_raw(game_root: Path) -> bytes:
    assets_path = game_root / "Legends of the Round Table_Data" / "sharedassets0.assets"
    env = UnityPy.load(str(assets_path))
    for obj in env.objects:
        if obj.path_id == 81723:
            return obj.get_raw_data()
    raise RuntimeError("Could not find ORKProject path_id 81723 in sharedassets0.assets")


def should_keep(value: str) -> bool:
    value = value.strip()
    if not value or not any(c.isalpha() for c in value):
        return False
    if value.startswith(SKIP_PREFIXES):
        return False
    if len(value) <= 1:
        return False
    return True


def extract_candidates(raw: bytes) -> list[dict[str, str]]:
    text = raw.decode("utf-8", errors="ignore")
    counts: Counter[tuple[str, str]] = Counter()

    for tag in TAGS:
        pattern = re.compile(rf"<{tag}[^>]*><!\[CDATA\[(.*?)\]\]></{tag}>", re.S)
        for match in pattern.finditer(text):
            value = match.group(1).strip()
            if should_keep(value):
                counts[(tag, value)] += 1

    rows = []
    for (tag, value), count in sorted(counts.items(), key=lambda item: (item[0][0], item[0][1])):
        rows.append({"tag": tag, "source": value, "count": str(count)})
    return rows


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--game-root",
        type=Path,
        default=Path(__file__).resolve().parents[2],
        help="Game root containing Legends of the Round Table.exe",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "exports" / "ork_cdata_candidates.csv",
    )
    args = parser.parse_args()

    rows = extract_candidates(get_ork_project_raw(args.game_root))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["tag", "source", "count"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} unique candidate rows to {args.output}")


if __name__ == "__main__":
    main()
