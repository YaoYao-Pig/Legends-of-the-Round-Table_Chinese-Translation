from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path


PUNCTUATION_MAP = str.maketrans(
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
        "《": "<",
        "》": ">",
        "“": '"',
        "”": '"',
        "‘": "'",
        "’": "'",
        "、": "/",
        "～": "~",
        "—": "-",
        "–": "-",
        "－": "-",
        "·": ".",
        "…": "...",
        "　": " ",
        "％": "%",
        "＋": "+",
        "＝": "=",
        "＃": "#",
        "＆": "&",
        "０": "0",
        "１": "1",
        "２": "2",
        "３": "3",
        "４": "4",
        "５": "5",
        "６": "6",
        "７": "7",
        "８": "8",
        "９": "9",
    }
)

CJK_TAG_RE = re.compile(r"<([^<>]*[\u3400-\u9fff][^<>]*)>")
TEXT_TAG_RE = re.compile(r"#text\.[A-Za-z0-9_.]+")
DROP_CAP_RE = re.compile(
    r"^\s*<size\\?=\d+(?:\.\d+)?%><sprite name\\?=[^>]+></size>\s*$",
    re.IGNORECASE,
)
ORK_TAG_FIXES = {
    "#<风格": "#<style",
    "#<樣式": "#<style",
    "#文本.粗体": "#text.bold",
    "#文字.粗體": "#text.bold",
    "#文本.斜体": "#text.italic",
    "#文字.斜體": "#text.italic",
    "#文本.正常": "#text.normal",
    "#文字.正常": "#text.normal",
    "#文本.颜色": "#text.color",
    "#文字.顏色": "#text.color",
}
TERM_FIXES = {
    "广告.": "公元",
    "利润:": "差额:",
    "裕度": "差额",
    "保证金": "差额",
    "基于差额的挑战": "基于差额的挑战",
    "攻击差额和防御差额": "攻击差额与防御差额",
    "身体状态苹果": "身体状态减值",
    "心脏状态苹果": "心境状态减值",
    "心状态恶意": "心境状态减值",
    "伤口苹果": "伤势减值",
    "累苹果": "疲劳减值",
    "马鲁斯将军等级": "通用减值",
    "马鲁斯身高": "高度减值",
    "马鲁斯高度": "高度减值",
    "海棠属": "减值",
    "马鲁斯": "减值",
    "Malus(": "减值(",
    "伤害马鲁斯": "伤势减值",
    "疲劳 Malus": "疲劳减值",
    " Malus": " 减值",
    "奖金(正数)或惩罚(负数)": "加成(正数)或减值(负数)",
    "奖励积分": "加成点数",
    "奖金:": "加成:",
    "奖金": "加成",
    "全部的": "总计",
    "攻击恶意": "攻击减值",
    "防御武器malus": "防御武器减值",
    "防御武器缺点": "防御武器减值",
    "总奖励或恶意": "总加成或减值",
    "阅读器": "旁白",
    "精选团钱": "所选队伍零用钱",
    "团体钱": "队伍零用钱",
    "胆怯量表": "怯懦槽",
    "怯懦量表": "怯懦槽",
    "心脏状态": "心境",
    "内心状态": "心境",
    "心态": "心境",
    "伤口病征": "伤势减值",
    "胆小鬼": "怯懦",
    "大胆": "勇敢",
    "计量表": "槽",
    "大小或推力": "斩击或刺击",
    "尺寸或推力": "斩击或刺击",
    "切割或推力": "斩击或刺击",
    "切割或刺击": "斩击或刺击",
    "大小攻击": "斩击攻击",
    "尺寸攻击": "斩击攻击",
    "已安装": "骑乘时",
    "安装后": "骑乘时",
}
SPRITE_TAG_RE = re.compile(
    r"<\s*(?:精灵名称|精靈名稱|精灵名|精靈名|sprite名称|sprite名稱)\s*\\?=\s*([^<>]+?)\s*>",
    re.IGNORECASE,
)


def split_xunity_line(line: str) -> tuple[str, str] | None:
    escaped = False
    for index, char in enumerate(line):
        if char == "=" and not escaped:
            return line[:index], line[index + 1 :]
        escaped = char == "\\" and not escaped
        if char != "\\":
            escaped = False
    return None


def sanitize_translation(source: str, value: str) -> str:
    if DROP_CAP_RE.fullmatch(source.strip()):
        return source

    value = value.translate(PUNCTUATION_MAP)

    source_text_tags = TEXT_TAG_RE.findall(source)
    value_text_tags = TEXT_TAG_RE.findall(value)
    if source_text_tags and len(source_text_tags) == len(value_text_tags):
        replacements = iter(source_text_tags)
        value = TEXT_TAG_RE.sub(lambda _match: next(replacements), value)

    for bad, good in ORK_TAG_FIXES.items():
        value = value.replace(bad, good)
    for bad, good in TERM_FIXES.items():
        value = value.replace(bad, good)
    if "\\n" not in source and "\\n" in value:
        value = re.sub(r"\s*\\n\s*", " ", value)

    def sprite_repl(match: re.Match[str]) -> str:
        return f"<sprite name\\={match.group(1).strip()}>"

    value = SPRITE_TAG_RE.sub(sprite_repl, value)

    # Google occasionally invents Chinese angle-bracket pseudo-tags, such as
    # <魔法书>. TMP treats those as markup, so keep the words and drop brackets.
    value = CJK_TAG_RE.sub(lambda match: match.group(1).strip("/"), value)
    return value


def sanitize_file(path: Path, dry_run: bool) -> int:
    text = path.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    changed = 0
    output: list[str] = []

    for line in lines:
        parts = split_xunity_line(line)
        if not parts or line.startswith("#"):
            output.append(line)
            continue

        source, value = parts
        sanitized = sanitize_translation(source, value)
        if sanitized != value:
            changed += 1
            line = f"{source}={sanitized}"
        output.append(line)

    if changed and not dry_run:
        backup = path.with_suffix(path.suffix + ".sanitizebak")
        if not backup.exists():
            shutil.copy2(path, backup)
        path.write_text("\n".join(output) + "\n", encoding="utf-8")

    return changed


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--text-dir",
        type=Path,
        default=Path(__file__).resolve().parents[2]
        / "BepInEx"
        / "Translation"
        / "zh-CN"
        / "Text",
    )
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    total = 0
    for path in sorted(args.text_dir.glob("*.txt")):
        if path.name.lower() == "_postprocessors.txt":
            continue
        changed = sanitize_file(path, args.dry_run)
        total += changed
        if changed:
            print(f"{path}: sanitized {changed} entries")

    print(f"Total sanitized entries: {total}")


if __name__ == "__main__":
    main()
