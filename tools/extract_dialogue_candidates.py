from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path

import UnityPy


FIELDS = {
    "Dialogue Text",
    "Menu Text",
    "Description",
    "DescriptionAventure en",
    "DescriptionAventure fr",
    "Name fr",
    "Name en",
    "NomAventure en",
    "NomAventure fr",
    "NomNPC fr",
    "NomNPC en",
    "TexteRoman en",
    "TexteRoman fr",
}


def is_valid_text(value: str) -> bool:
    if not value or len(value) > 5000 or "\x00" in value:
        return False
    printable = sum(1 for c in value if c.isprintable() or c in "\r\n\t")
    return printable / max(1, len(value)) > 0.95


def scan_length_prefixed_strings(data: bytes) -> list[tuple[int, str]]:
    hits: list[tuple[int, str]] = []
    for offset in range(0, len(data) - 4, 4):
        length = int.from_bytes(data[offset : offset + 4], "little", signed=True)
        if not 1 <= length <= 5000 or offset + 4 + length > len(data):
            continue
        try:
            value = data[offset + 4 : offset + 4 + length].decode("utf-8")
        except UnicodeDecodeError:
            continue
        if is_valid_text(value):
            hits.append((offset, value))
    return hits


def get_dialogue_database_raw(game_root: Path) -> bytes:
    assets_path = game_root / "Legends of the Round Table_Data" / "sharedassets6.assets"
    env = UnityPy.load(str(assets_path))
    for obj in env.objects:
        if obj.path_id == 2735:
            return obj.get_raw_data()
    raise RuntimeError("Could not find LotRTArticy DialogueDatabase path_id 2735 in sharedassets6.assets")


def extract_candidates(raw: bytes) -> list[dict[str, str]]:
    strings = scan_length_prefixed_strings(raw)
    counts: Counter[tuple[str, str]] = Counter()
    first_offsets: dict[tuple[str, str], int] = {}

    for index, (offset, field) in enumerate(strings):
        if field not in FIELDS or index + 1 >= len(strings):
            continue
        value = strings[index + 1][1]
        if value.startswith("CustomFieldType_"):
            continue
        if value in FIELDS or value in {"Pictures", "Articy Id", "Technical Name"}:
            continue
        if value.startswith("[file:///") or value in {"[]", "True", "False"}:
            continue
        key = (field, value)
        counts[key] += 1
        first_offsets.setdefault(key, offset)

    rows = []
    for (field, value), count in sorted(counts.items(), key=lambda item: (item[0][0], item[0][1])):
        rows.append(
            {
                "field": field,
                "source": value,
                "count": str(count),
                "first_offset_hex": hex(first_offsets[(field, value)]),
            }
        )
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
        default=Path(__file__).resolve().parents[1] / "exports" / "dialogue_candidates.csv",
    )
    args = parser.parse_args()

    rows = extract_candidates(get_dialogue_database_raw(args.game_root))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["field", "source", "count", "first_offset_hex"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} unique candidate rows to {args.output}")


if __name__ == "__main__":
    main()
