from __future__ import annotations

import argparse
import csv
from pathlib import Path

import UnityPy


def align4(value: int) -> int:
    return (value + 3) & ~3


class RawReader:
    def __init__(self, data: bytes) -> None:
        self.data = data
        self.offset = 0

    def seek(self, offset: int) -> None:
        self.offset = offset

    def i32(self) -> int:
        value = int.from_bytes(self.data[self.offset : self.offset + 4], "little", signed=True)
        self.offset += 4
        return value

    def string(self) -> str:
        length = self.i32()
        if length < 0 or length > 1_000_000:
            raise ValueError(f"Invalid string length {length} at 0x{self.offset - 4:x}")
        raw = self.data[self.offset : self.offset + length]
        self.offset = align4(self.offset + length)
        return raw.decode("utf-8", errors="replace")

    def skip_bytes_aligned(self, length: int) -> None:
        self.offset = align4(self.offset + length)


def get_i2_language_source_raw(game_root: Path) -> bytes:
    assets_path = game_root / "Legends of the Round Table_Data" / "resources.assets"
    env = UnityPy.load(str(assets_path))
    for obj in env.objects:
        if obj.path_id == 380716:
            return obj.get_raw_data()
    raise RuntimeError("Could not find I2Languages object path_id 380716 in resources.assets")


def parse_terms(raw: bytes) -> list[dict[str, str]]:
    reader = RawReader(raw)

    # MonoBehaviour header plus name ends at 0x38 for this build.
    reader.seek(0x38)
    term_count = reader.i32()
    rows: list[dict[str, str]] = []

    for _ in range(term_count):
        term = reader.string()
        term_type = reader.i32()
        language_count = reader.i32()
        values = [reader.string() for _ in range(language_count)]
        flag_count = reader.i32()
        reader.skip_bytes_aligned(flag_count)
        description = reader.string()

        rows.append(
            {
                "term": term,
                "fr": values[0] if len(values) > 0 else "",
                "en": values[1] if len(values) > 1 else "",
                "type": str(term_type),
                "description": description,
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
        default=Path(__file__).resolve().parents[1] / "exports" / "i2_languages.csv",
    )
    args = parser.parse_args()

    raw = get_i2_language_source_raw(args.game_root)
    rows = parse_terms(raw)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["term", "fr", "en", "type", "description"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {args.output}")


if __name__ == "__main__":
    main()
