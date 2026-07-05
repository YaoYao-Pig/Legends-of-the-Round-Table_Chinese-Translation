from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import csv
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
WORK = ROOT / "_translation_work"

PLACEHOLDER_RE = re.compile(
    r"(\{\[[^\]]+\]\}|\{[^{}]+\}|<[^>]+>|#\+y\d+#|#var[A-Za-z0-9_]+#|#resources\.[^#\s]+#|#text\.[A-Za-z0-9_.]+|#<style|\\n)"
)
CJK_RE = re.compile(r"[\u3400-\u9fff]")
LATIN_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]")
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
    "Adventure glory points": "冒险荣耀点数",
    "Glory points accumulated in this adventure. Each adventure has the potential to reward up to 12 Glory Points. Each Glory Point received also gives 1 Vocation Point to each of the knights in your group.\n#+y15#\n#text.boldYou have #varfloatAdvCumulatedGloryPoints# points out of 12.#<style": "本次冒险累计荣耀点.每次冒险最多可获得 12 点荣耀.每获得 1 点荣耀,队伍中每位骑士也获得 1 点职业点.\n#+y15#\n#text.bold你有 #varfloatAdvCumulatedGloryPoints#/12 点.#<style",
    "Points de gloire cumulés au cours de cette aventure. Chaque aventure octroie un maximum de 12 Points de gloire. Chaque Point de gloire reçu donne aussi 1 Point de vocation aux chevaliers faisant partie du groupe.\n#+y15#\n#text.boldVous avez #varfloatAdvCumulatedGloryPoints# points sur 12.#<style": "本次冒险累计荣耀点.每次冒险最多可获得 12 点荣耀.每获得 1 点荣耀,队伍中每位骑士也获得 1 点职业点.\n#+y15#\n#text.bold你有 #varfloatAdvCumulatedGloryPoints#/12 点.#<style",
    "Glory points accumulated in this adventure. Each adventure has the potential to reward up to 12 Glory Points. Each Glory Point received also gives 1 Vocation Point to each of the knights in your group.\n#+y15#\nYou have 0 points out of 12.": "本次冒险累计荣耀点.\n#+y15#\n每次冒险最多可获得 12 点荣耀.每获得 1 点荣耀,队伍中每位骑士也获得 1 点职业点.\n#+y15#\n你有 0/12 点.",
    "Continue": "继续",
    "Options": "选项",
    "Main Menu": "主菜单",
    "Quit": "退出",
    "Report a bug": "报告错误",
    "{ Report a bug }": "{ 报告错误 }",
    "<color=#DEDE91>C</color>ontinue": "<color=#DEDE91>继续</color>",
    "<color=#DEDE91>O</color>ptions": "<color=#DEDE91>选项</color>",
    "<color=#DEDE91>M</color>ain Menu": "<color=#DEDE91>主菜单</color>",
    "<color=#DEDE91>Q</color>uit": "<color=#DEDE91>退出</color>",
}

TOOLTIP_OVERRIDES = {
    "Group Money": "队伍零用钱",
    "Argent de Groupe": "队伍零用钱",
    "Total Group Money": "队伍零用钱合计",
    "Selected group money": "所选队伍零用钱",
    "Heart State": "心境",
    "Heart states": "心境状态",
    "État de cœur": "心境",
    "This sum does not represent the actual wealth of your knights (determined by their Standard of Living), but simply the spare change they have set aside for discretionary spending during the adventure. \n#+y15#\nThe amount knights bring to spend while on an adventure depends on their Standard of Living.\n#+y15#\nExtravagant = 240 pennies\nRich = 120 pennies\nNormal = 60 pennies\nPoor = 0 penny": "队伍本次冒险可花用的零用钱,不代表骑士真实财富.\n#+y15#\n金额由生活水平决定:\n奢华=240便士\n富裕=120便士\n普通=60便士\n贫穷=0便士",
    "When the gauge is full, the character's Heart State goes to “coward.” The gauge shows the relationship between the selected fighter's Cowardice Points and Cowardice Threshold.\n#+y15#\nA character's Cowardice Threshold is determined by Will + Strategy.\n#+y15#\nCowardice Points are determined by the difference in Morale between the two sides of a battle.\n#+y15#\nMorale is determined by the wounds opponents have inflicted to the other side in battle.": "槽满时,角色心境变为\"怯懦\".\n#+y15#\n怯懦槽显示:当前怯懦点/怯懦阈值.\n#+y15#\n阈值=意志+策略.\n怯懦点=双方士气差.\n士气由战斗伤势决定.",
    "Lorsque cette jauge est pleine, l'État de cœur du personnage devient « couard ». Cette jauge exprime le rapport entre les Points de couardise du combattant sélectionné et son Seuil de couardise.\n#+y15#\nLe Seuil de couardise d'un personnage est déterminé par Volonté + Stratégie.\n#+y15#\nLa différence de Moral entre les deux camps détermine le nombre de Points de Couardise.\n#+y15#\nLe Moral d'un camp varie en fonction des blessures qu’ils ont infligées au camp opposé lors du combat.": "槽满时,角色心境变为\"怯懦\".\n#+y15#\n怯懦槽显示:当前怯懦点/怯懦阈值.\n#+y15#\n阈值=意志+策略.\n怯懦点=双方士气差.\n士气由战斗伤势决定.",
    "Cowardice Gauge": "怯懦槽",
    "Cowardice Points": "怯懦点",
    "Cowardice Points Displayed": "显示怯懦点",
    "Cowardice Threshold": "怯懦阈值",
}

MANUAL_OVERRIDES.update(TOOLTIP_OVERRIDES)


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


def sanitize_translation(source: str, text: str) -> str:
    text = text.translate(PUNCTUATION_MAP)
    text = CJK_TAG_RE.sub(lambda match: match.group(1).strip("/"), text)
    if "\n" not in source and "\\n" not in source and ("\\n" in text or "\n" in text):
        text = re.sub(r"\s*(?:\\n|\n)\s*", " ", text)
    return text.strip()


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


def preview(text: str, limit: int = 90) -> str:
    return text[:limit].encode("ascii", errors="backslashreplace").decode("ascii")


def load_cache(path: Path) -> dict[str, str]:
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def save_cache(path: Path, cache: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(cache, ensure_ascii=False, indent=2, sort_keys=True), encoding="utf-8")


def escape_xunity(value: str) -> str:
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    value = value.replace("\n", "\\n")
    return value.replace("=", "\\=")


def should_translate(text: str, max_chars: int) -> bool:
    text = text.strip()
    if not text or len(text) > max_chars:
        return False
    if CJK_RE.search(text) or SINGLE_LATIN_RE.fullmatch(text):
        return False
    if not LATIN_RE.search(text):
        return False
    return True


def read_ork(path: Path, max_chars: int) -> dict[str, int]:
    results: dict[str, int] = {}
    if not path.exists():
        return results
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            source = (row.get("source") or "").strip()
            if should_translate(source, max_chars):
                results[source] = max(results.get(source, 0), int(row.get("count") or 1))
    return results


def read_dialogue(path: Path, max_chars: int) -> dict[str, int]:
    results: dict[str, int] = {}
    if not path.exists():
        return results
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            source = (row.get("source") or "").strip()
            if should_translate(source, max_chars):
                results[source] = max(results.get(source, 0), int(row.get("count") or 1))
    return results


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ork", type=Path, default=WORK / "exports" / "ork_cdata_candidates.csv")
    parser.add_argument("--dialogue", type=Path, default=WORK / "exports" / "dialogue_candidates.csv")
    parser.add_argument("--cache", type=Path, default=WORK / "cache" / "extracted_assets_google_zh-CN.json")
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "BepInEx" / "Translation" / "zh-CN" / "Text" / "_ExtractedAssetsSeedTranslations.txt",
    )
    parser.add_argument("--target", default="zh-CN")
    parser.add_argument("--source", default="auto")
    parser.add_argument("--only", choices=["all", "ork", "dialogue"], default="all")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--delay", type=float, default=0.08)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--max-chars", type=int, default=1200)
    parser.add_argument("--cache-only", action="store_true")
    args = parser.parse_args()

    candidates: dict[str, int] = {}
    if args.only in ("all", "ork"):
        candidates.update(read_ork(args.ork, args.max_chars))
    if args.only in ("all", "dialogue"):
        for source, count in read_dialogue(args.dialogue, args.max_chars).items():
            candidates[source] = max(candidates.get(source, 0), count)

    ordered = sorted(candidates.items(), key=lambda item: (-item[1], len(item[0]), item[0].lower()))
    if args.limit > 0:
        ordered = ordered[: args.limit]

    cache = load_cache(args.cache)
    translations: dict[str, str] = {}
    missing: list[str] = []

    for index, (source_text, _count) in enumerate(ordered, 1):
        if source_text in MANUAL_OVERRIDES:
            zh = MANUAL_OVERRIDES[source_text]
            cache[source_text] = zh
        elif source_text in cache:
            zh = cache[source_text]
        elif args.cache_only:
            continue
        else:
            missing.append(source_text)
            continue

        zh = sanitize_translation(source_text, zh)
        if zh and zh != source_text:
            translations[source_text] = zh

        if index % 100 == 0:
            print(f"Loaded {index}/{len(ordered)}")

    if missing and not args.cache_only:
        print(f"Network translations needed: {len(missing)}")

        def translate_one(source_text: str) -> tuple[str, str | None, str | None]:
            last_error: str | None = None
            for attempt in range(3):
                try:
                    zh = google_translate(source_text, args.target, args.source)
                    if args.delay > 0:
                        time.sleep(args.delay)
                    return source_text, zh, None
                except Exception as exc:  # noqa: BLE001 - keep batch translation moving.
                    last_error = str(exc)
                    time.sleep(0.5 + attempt)
            return source_text, None, last_error

        workers = max(1, args.workers)
        completed = 0
        with ThreadPoolExecutor(max_workers=workers) as executor:
            futures = [executor.submit(translate_one, source_text) for source_text in missing]
            for future in as_completed(futures):
                source_text, zh, error = future.result()
                completed += 1
                if error:
                    print(f"Failed: {preview(source_text)!r}: {error}")
                elif zh is not None:
                    cache[source_text] = zh
                    zh = sanitize_translation(source_text, zh)
                    if zh and zh != source_text:
                        translations[source_text] = zh

                if completed % 50 == 0:
                    save_cache(args.cache, cache)
                    print(f"Translated missing {completed}/{len(missing)}")

    save_cache(args.cache, cache)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8", newline="\n") as f:
        f.write("# Generated from ORK and Dialogue extracted assets.\n")
        f.write("# Re-run _translation_work/tools/translate_extracted_assets_to_xunity_seed.py to refresh.\n")
        for source_text, zh in sorted(translations.items(), key=lambda item: item[0].lower()):
            f.write(f"{escape_xunity(source_text)}={escape_xunity(zh)}\n")

    print(f"Candidates considered: {len(ordered)}")
    print(f"Wrote {len(translations)} translations to {args.output}")


if __name__ == "__main__":
    main()
