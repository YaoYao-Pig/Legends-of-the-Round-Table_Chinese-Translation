from __future__ import annotations

import argparse
import csv
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path


PLACEHOLDER_RE = re.compile(r"(\{\[[^\]]+\]\}|<[^>]+>|#(?:[^#\s]+)#)")
CJK_TAG_RE = re.compile(r"<([^<>]*[\u3400-\u9fff][^<>]*)>")
SINGLE_LATIN_RE = re.compile(r"^[A-Z]$")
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
MANUAL_OVERRIDES = {
    "<size=70%>AD.</size>0": "<size=70%>公元</size>0",
    "<size=70%>AD.</size>510": "<size=70%>公元</size>510",
    "<size=70%>AD.</size> 517": "<size=70%>公元</size>517",
    "AD.0": "公元0",
    "AD.510": "公元510",
    "AD. 517": "公元517",
    "Bonus": "加成",
    "Malus": "减值",
    "Total": "总计",
    "Margin": "差额",
    "Margin:": "差额:",
    "Marge :": "差额:",
    "Card": "卡牌",
    "Troubadour Mode Bonus": "游吟诗人模式加成",
    "Bonus du mode troubadour": "游吟诗人模式加成",
    "Body State Malus": "身体状态减值",
    "Body State Malus applied to the character's challenges": "应用于角色挑战的身体状态减值",
    "Heart State Malus": "心境状态减值",
    "Heart state malus applied to the character's challenges": "应用于角色挑战的心境状态减值",
    "Tired Malus": "疲劳减值",
    "Fatigue malus": "疲劳减值",
    "Malus de fatigue": "疲劳减值",
    "Wounds malus": "伤势减值",
    "Malus de blessures": "伤势减值",
    "Attack malus:": "攻击减值:",
    "Attack weapon malus": "攻击武器减值",
    "Attack weapon malus:": "攻击武器减值:",
    "Defense weapon malus:": "防御武器减值:",
    "Defense weapon malus (opponent):": "防御武器减值(对手):",
    "Malus d'attaque :": "攻击减值:",
    "Malus d'attaque d'arme :": "攻击武器减值:",
    "Malus d'attaque d'arme (adversaire) :": "攻击武器减值(对手):",
    "Malus de défense d'arme :": "防御武器减值:",
    "Malus de défense d'arme (adversaire) :": "防御武器减值(对手):",
    "Bonus ou Malus totaux ajoutés aux défis du personnage": "添加到角色挑战中的总加成或减值",
    "Total Bonuses or Maluses added to the character's challenges": "添加到角色挑战中的总加成或减值",
    "Margin between 0 and 2. Your shield has a {[Percentage]}% chance of breaking": "差额在 0 到 2 之间.你的盾牌有 {[Percentage]}% 的几率破裂",
    "Marge entre 0 et 2. Votre écu a {[Percentage]}% de chance de se briser.": "差额在 0 到 2 之间.你的盾牌有 {[Percentage]}% 的几率破裂",
    "<color=#DEDE91>C</color>ontinue": "<color=#DEDE91>继续</color>",
    "<color=#DEDE91>O</color>ptions": "<color=#DEDE91>选项</color>",
    "<color=#DEDE91>M</color>ain Menu": "<color=#DEDE91>主菜单</color>",
    "<color=#DEDE91>Q</color>uit": "<color=#DEDE91>退出</color>",
    "<color=#DEDE91>R</color>estart battle</size></color>": "<color=#DEDE91>重新开始战斗</color>",
    "<color=#DEDE91>A</color>bandon quest</size></color>": "<color=#DEDE91>放弃任务</color>",
    "<color=#DEDE91>R</color>ecommencer la bataille</size></color>": "<color=#DEDE91>重新开始战斗</color>",
    "<color=#DEDE91>A</color>bandonner la quête</size></color>": "<color=#DEDE91>放弃任务</color>",
    "Continue": "继续",
    "Options": "选项",
    "Main Menu": "主菜单",
    "Quit": "退出",
    "Report a bug": "报告错误",
    "{ Report a bug }": "{ 报告错误 }",
    "Selected group money": "所选队伍零用钱",
    "Argent du groupe sélectionné": "所选队伍零用钱",
    "Heart State": "心境",
    "État de cœur": "心境",
}


def protect(text: str) -> tuple[str, dict[str, str]]:
    replacements: dict[str, str] = {}

    def repl(match: re.Match[str]) -> str:
        token = f"__LOT_PLACEHOLDER_{len(replacements)}__"
        replacements[token] = match.group(0)
        return token

    return PLACEHOLDER_RE.sub(repl, text), replacements


def unprotect(text: str, replacements: dict[str, str]) -> str:
    for token, original in replacements.items():
        text = text.replace(token, original)
        text = text.replace(token.lower(), original)
    return text


def google_translate(text: str, target: str, source: str, timeout: int = 25) -> str:
    protected, replacements = protect(text)
    params = urllib.parse.urlencode(
        {
            "client": "gtx",
            "sl": source,
            "tl": target,
            "dt": "t",
            "q": protected,
        }
    )
    url = "https://translate.googleapis.com/translate_a/single?" + params
    with urllib.request.urlopen(url, timeout=timeout) as response:
        payload = json.loads(response.read().decode("utf-8"))
    translated = "".join(part[0] for part in payload[0] if part and part[0])
    return unprotect(translated, replacements).strip()


def sanitize_translation(text: str) -> str:
    text = text.translate(PUNCTUATION_MAP)
    return CJK_TAG_RE.sub(lambda match: match.group(1).strip("/"), text)


def load_cache(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def save_cache(path: Path, cache: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(cache, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")


def escape_xunity(value: str) -> str:
    value = value.replace("\r\n", "\\n").replace("\n", "\\n").replace("\r", "\\n")
    return value.replace("=", "\\=")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--input",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "exports" / "i2_languages.csv",
    )
    parser.add_argument(
        "--cache",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "cache" / "i2_google_zh-CN.json",
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(__file__).resolve().parents[1] / "exports" / "i2_languages_zh_machine.csv",
    )
    parser.add_argument(
        "--xunity-output",
        type=Path,
        default=Path(__file__).resolve().parents[2]
        / "BepInEx"
        / "Translation"
        / "zh-CN"
        / "Text"
        / "_I2SeedTranslations.txt",
    )
    parser.add_argument("--target", default="zh-CN")
    parser.add_argument("--source", default="auto")
    parser.add_argument("--delay", type=float, default=0.12)
    args = parser.parse_args()

    rows = list(csv.DictReader(args.input.open("r", encoding="utf-8-sig", newline="")))
    cache = load_cache(args.cache)
    output_rows: list[dict[str, str]] = []

    for index, row in enumerate(rows, 1):
        source_text = row.get("en") or row.get("fr") or row.get("term") or ""
        source_text = source_text.strip()
        if not source_text:
            zh = ""
        elif source_text in MANUAL_OVERRIDES:
            zh = MANUAL_OVERRIDES[source_text]
            cache[source_text] = zh
        elif SINGLE_LATIN_RE.fullmatch(source_text):
            zh = source_text
            cache[source_text] = zh
        elif source_text in cache:
            zh = sanitize_translation(cache[source_text])
            cache[source_text] = zh
        else:
            zh = sanitize_translation(google_translate(source_text, args.target, args.source))
            cache[source_text] = zh
            save_cache(args.cache, cache)
            time.sleep(args.delay)

        output_rows.append({**row, "zh_machine": zh})
        if index % 100 == 0:
            print(f"Translated {index}/{len(rows)}")

    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    with args.output_csv.open("w", encoding="utf-8-sig", newline="") as f:
        fieldnames = ["term", "fr", "en", "zh_machine", "type", "description"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(output_rows)

    translations: dict[str, str] = {}
    for row in output_rows:
        zh = row["zh_machine"].strip()
        if not zh:
            continue
        for key in (row.get("en", ""), row.get("fr", "")):
            key = key.strip()
            if key and key != zh:
                translations.setdefault(key, zh)

    args.xunity_output.parent.mkdir(parents=True, exist_ok=True)
    with args.xunity_output.open("w", encoding="utf-8", newline="\n") as f:
        f.write("# Generated from _translation_work/exports/i2_languages.csv\n")
        for key, value in sorted(translations.items(), key=lambda item: item[0].lower()):
            f.write(f"{escape_xunity(key)}={escape_xunity(value)}\n")

    save_cache(args.cache, cache)
    print(f"Wrote {len(output_rows)} translated CSV rows to {args.output_csv}")
    print(f"Wrote {len(translations)} XUnity seed entries to {args.xunity_output}")


if __name__ == "__main__":
    main()
