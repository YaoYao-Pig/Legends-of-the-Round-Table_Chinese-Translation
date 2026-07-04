from __future__ import annotations

import shutil
from pathlib import Path


TEXT_DIR = (
    Path(__file__).resolve().parents[1]
    / "package_overlay"
    / "BepInEx"
    / "Translation"
    / "zh-CN"
    / "Text"
)

MANUAL_TRANSLATIONS = {
    "<size\\=70%>AD.</size>0": "<size\\=70%>公元</size>0",
    "<size\\=70%>AD.</size>510": "<size\\=70%>公元</size>510",
    "<size\\=70%>AD.</size> 517": "<size\\=70%>公元</size>517",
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
    "Margin between 0 and 2. Your shield has a 33% chance of breaking": "差额在 0 到 2 之间.你的盾牌有 33% 的几率破裂",
    "Adventure glory points": "冒险荣耀点数",
    "Glory points accumulated in this adventure. Each adventure has the potential to reward up to 12 Glory Points. Each Glory Point received also gives 1 Vocation Point to each of the knights in your group.\\n#+y15#\\n#text.boldYou have #varfloatAdvCumulatedGloryPoints# points out of 12.#<style": "本次冒险累计荣耀点.每次冒险最多可获得 12 点荣耀.每获得 1 点荣耀,队伍中每位骑士也获得 1 点职业点.\\n#+y15#\\n#text.bold你有 #varfloatAdvCumulatedGloryPoints#/12 点.#<style",
    "Points de gloire cumulés au cours de cette aventure. Chaque aventure octroie un maximum de 12 Points de gloire. Chaque Point de gloire reçu donne aussi 1 Point de vocation aux chevaliers faisant partie du groupe.\\n#+y15#\\n#text.boldVous avez #varfloatAdvCumulatedGloryPoints# points sur 12.#<style": "本次冒险累计荣耀点.每次冒险最多可获得 12 点荣耀.每获得 1 点荣耀,队伍中每位骑士也获得 1 点职业点.\\n#+y15#\\n#text.bold你有 #varfloatAdvCumulatedGloryPoints#/12 点.#<style",
    "Glory points accumulated in ": "本次冒险累计",
    "this adventure. Each adventure": "荣耀点.每次冒险",
    "this adventure. Each adventure ": "荣耀点.每次冒险",
    "has the potential to reward up ": "最多可获得",
    "to 12 Glory Points. Each Glory ": "12 点荣耀.每点",
    "Point received also gives 1 ": "荣耀还会给予",
    "Vocation Point to each of the ": "每位骑士 1 点",
    "knights in your group.": "职业点数.",
    "You have 0 points out of 12.": "你有 0/12 点.",
    "<color\\=#DEDE91>C</color>ontinue": "<color\\=#DEDE91>继续</color>",
    "<color\\=#DEDE91>O</color>ptions": "<color\\=#DEDE91>选项</color>",
    "<color\\=#DEDE91>M</color>ain Menu": "<color\\=#DEDE91>主菜单</color>",
    "<color\\=#DEDE91>Q</color>uit": "<color\\=#DEDE91>退出</color>",
    "<color\\=#DEDE91>R</color>estart battle</size></color>": "<color\\=#DEDE91>重新开始战斗</color>",
    "<color\\=#DEDE91>A</color>bandon quest</size></color>": "<color\\=#DEDE91>放弃任务</color>",
    "<color\\=#DEDE91>R</color>ecommencer la bataille</size></color>": "<color\\=#DEDE91>重新开始战斗</color>",
    "<color\\=#DEDE91>A</color>bandonner la quête</size></color>": "<color\\=#DEDE91>放弃任务</color>",
    "Continue": "继续",
    "Options": "选项",
    "Main Menu": "主菜单",
    "Quit": "退出",
    "Report a bug": "报告错误",
    "{ Report a bug }": "{ 报告错误 }",
    "M": "M",
    "O": "O",
    "Q": "Q",
    "R": "R",
    "C": "C",
    "A": "A",
}


def split_xunity_line(line: str) -> tuple[str, str] | None:
    escaped = False
    for index, char in enumerate(line):
        if char == "=" and not escaped:
            return line[:index], line[index + 1 :]
        escaped = char == "\\" and not escaped
        if char != "\\":
            escaped = False
    return None


def rewrite_file(path: Path) -> int:
    text = path.read_text(encoding="utf-8-sig")
    output: list[str] = []
    changed = 0

    for line in text.splitlines():
        parts = split_xunity_line(line)
        if parts and not line.startswith("#"):
            source, value = parts
            replacement = MANUAL_TRANSLATIONS.get(source)
            if replacement is not None and replacement != value:
                line = f"{source}={replacement}"
                changed += 1
        output.append(line)

    if changed:
        backup = path.with_suffix(path.suffix + ".manualbak")
        if not backup.exists():
            shutil.copy2(path, backup)
        path.write_text("\n".join(output) + "\n", encoding="utf-8")
    return changed


def write_manual_file() -> None:
    path = TEXT_DIR / "_ManualFixes.txt"
    lines = ["# High-priority fixes for split drop caps, menu terms, and cramped tooltips."]
    for source, value in MANUAL_TRANSLATIONS.items():
        lines.append(f"{source}={value}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    total = 0
    for name in ("_AutoGeneratedTranslations.txt", "_I2SeedTranslations.txt", "_ExtractedAssetsSeedTranslations.txt"):
        path = TEXT_DIR / name
        if path.exists():
            changed = rewrite_file(path)
            total += changed
            print(f"{path}: applied {changed} fixes")

    write_manual_file()
    print(f"Wrote {TEXT_DIR / '_ManualFixes.txt'}")
    print(f"Total fixes applied to existing files: {total}")


if __name__ == "__main__":
    main()
