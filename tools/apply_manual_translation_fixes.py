from __future__ import annotations

import shutil
from pathlib import Path


TEXT_DIR = (
    Path(__file__).resolve().parents[2]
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

TOOLTIP_TRANSLATIONS = {
    "Group Money": "队伍零用钱",
    "Argent de Groupe": "队伍零用钱",
    "Total Group Money": "队伍零用钱合计",
    "Selected group money": "所选队伍零用钱",
    "Argent du groupe sélectionné": "所选队伍零用钱",
    "Heart State": "心境",
    "Heart states": "心境状态",
    "État de cœur": "心境",
    "This sum does not represent the actual wealth of your knights (determined by their Standard of Living), but simply the spare change they have set aside for discretionary spending during the adventure. \\n#+y15#\\nThe amount knights bring to spend while on an adventure depends on their Standard of Living.\\n#+y15#\\nExtravagant \\= 240 pennies\\nRich \\= 120 pennies\\nNormal \\= 60 pennies\\nPoor \\= 0 penny": "队伍本次冒险可花用的零用钱,不代表骑士真实财富.\\n#+y15#\\n金额由生活水平决定:\\n奢华\\=240便士\\n富裕\\=120便士\\n普通\\=60便士\\n贫穷\\=0便士",
    "When the gauge is full, the character's Heart State goes to “coward.” The gauge shows the relationship between the selected fighter's Cowardice Points and Cowardice Threshold.\\n#+y15#\\nA character's Cowardice Threshold is determined by Will + Strategy.\\n#+y15#\\nCowardice Points are determined by the difference in Morale between the two sides of a battle.\\n#+y15#\\nMorale is determined by the wounds opponents have inflicted to the other side in battle.": "槽满时,角色心境变为\"怯懦\".\\n#+y15#\\n怯懦槽显示:当前怯懦点/怯懦阈值.\\n#+y15#\\n阈值\\=意志+策略.\\n怯懦点\\=双方士气差.\\n士气由战斗伤势决定.",
    "Lorsque cette jauge est pleine, l'État de cœur du personnage devient « couard ». Cette jauge exprime le rapport entre les Points de couardise du combattant sélectionné et son Seuil de couardise.\\n#+y15#\\nLe Seuil de couardise d'un personnage est déterminé par Volonté + Stratégie.\\n#+y15#\\nLa différence de Moral entre les deux camps détermine le nombre de Points de Couardise.\\n#+y15#\\nLe Moral d'un camp varie en fonction des blessures qu’ils ont infligées au camp opposé lors du combat.": "槽满时,角色心境变为\"怯懦\".\\n#+y15#\\n怯懦槽显示:当前怯懦点/怯懦阈值.\\n#+y15#\\n阈值\\=意志+策略.\\n怯懦点\\=双方士气差.\\n士气由战斗伤势决定.",
    "Cowardice Gauge": "怯懦槽",
    "Cowardice Points": "怯懦点",
    "Cowardice Points Displayed": "显示怯懦点",
    "Cowardice Threshold": "怯懦阈值",
    "This sum does not represent ": "本次冒险零用钱,",
    "the actual wealth of your ": "不代表真实财富.",
    "knights (determined by their ": "金额由生活水平决定.",
    "Standard of Living), but simply ": "仅供冒险中花费.",
    "the spare change they have set ": "各等级金额如下:",
    "aside for discretionary ": "",
    "spending during the adventure. \\r": "",
    "The amount knights bring to ": "奢华\\=240便士",
    "spend while on an adventure ": "富裕\\=120便士",
    "depends on their Standard of ": "普通\\=60便士",
    "Living.\\r": "贫穷\\=0便士",
    "Extravagant \\= 240 pennies": "奢华\\=240便士",
    "Rich \\= 120 pennies": "富裕\\=120便士",
    "Normal \\= 60 pennies": "普通\\=60便士",
    "Poor \\= 0 penny": "贫穷\\=0便士",
    "When the gauge is full, the ": "槽满时,心境变为\"怯懦\".",
    "character's Heart State goes to ": "怯懦槽显示",
    "“coward.” The gauge shows the ": "当前怯懦点/阈值.",
    "relationship between the ": "",
    "selected fighter's Cowardice ": "",
    "Points and Cowardice Threshold.\\r": "",
    "A character's Cowardice ": "怯懦阈值\\=",
    "Threshold is determined by Will ": "意志",
    "+ Strategy.\\r": "+策略.\\r",
    "Cowardice Points are ": "怯懦点\\=",
    "determined by the difference in ": "双方士气差.",
    "Morale between the two sides ": "",
    "of a battle.\\r": "",
    "Morale is determined by the ": "士气",
    "wounds opponents have ": "战斗伤势",
    "inflicted to the other side in ": "决定.",
    "battle.": "",
}

MANUAL_TRANSLATIONS.update(TOOLTIP_TRANSLATIONS)

INTRO_STORY_TRANSLATIONS = {
    "*Long, long ago, on the Isle of Britain, there ruled a king named Uther Pendragon. He became enamoured with Igraine, wife of the Duke of Cornwall. Under a spell cast by the enchanter Merlin, the couple conceived an illegitimate child. After birth, the child, Arthur, was entrusted to the attentive care of a knight. Ector raised Arthur as his son, alongside his natural son, Kay.": "很久很久以前,不列颠岛上有一位名叫乌瑟.潘德拉贡的国王.他爱上了康沃尔公爵的妻子伊格莱恩.在魔法师梅林施下的法术中,两人孕育了一个私生子.孩子出生后被托付给骑士埃克托悉心照料.埃克托把亚瑟当作自己的儿子抚养,与亲生儿子凯一同长大.",
    "Long, long ago, on the Isle of Britain, there ruled a king named Uther Pendragon. He became enamoured with Igraine, wife of the Duke of Cornwall. Under a spell cast by the enchanter Merlin, the couple conceived an illegitimate child. After birth, the child, Arthur, was entrusted to the attentive care of a knight. Ector raised Arthur as his son, alongside his natural son, Kay.": "很久很久以前,不列颠岛上有一位名叫乌瑟.潘德拉贡的国王.他爱上了康沃尔公爵的妻子伊格莱恩.在魔法师梅林施下的法术中,两人孕育了一个私生子.孩子出生后被托付给骑士埃克托悉心照料.埃克托把亚瑟当作自己的儿子抚养,与亲生儿子凯一同长大.",
    "ong, long ago, on the Isle of Britain, there ruled a king named Uther Pendragon. He became enamoured with Igraine, wife of the Duke of Cornwall. Under a spell cast by the enchanter Merlin, the couple conceived an illegitimate child. After birth, the child, Arthur, was entrusted to the attentive care of a knight. Ector raised Arthur as his son, alongside his natural son, Kay.": "很久很久以前,不列颠岛上有一位名叫乌瑟.潘德拉贡的国王.他爱上了康沃尔公爵的妻子伊格莱恩.在魔法师梅林施下的法术中,两人孕育了一个私生子.孩子出生后被托付给骑士埃克托悉心照料.埃克托把亚瑟当作自己的儿子抚养,与亲生儿子凯一同长大.",
    "*After Uther’s death, the kingdom became unstable, facing attacks from the Saxons and internal squabbling. One day, a magnificent sword embedded in a rock appeared in London. Reputed as a wise man, Merlin declared that whoever succeeded in withdrawing the sword from the stone would become the High King of Britain.": "乌瑟死后,王国动荡不安,既遭受撒克逊人的进攻,内部也纷争不断.一天,一柄插在岩石中的华美长剑出现在伦敦.以智慧闻名的梅林宣称,谁能从石中拔出这把剑,谁就将成为不列颠的至高王.",
    "After Uther’s death, the kingdom became unstable, facing attacks from the Saxons and internal squabbling. One day, a magnificent sword embedded in a rock appeared in London. Reputed as a wise man, Merlin declared that whoever succeeded in withdrawing the sword from the stone would become the High King of Britain.": "乌瑟死后,王国动荡不安,既遭受撒克逊人的进攻,内部也纷争不断.一天,一柄插在岩石中的华美长剑出现在伦敦.以智慧闻名的梅林宣称,谁能从石中拔出这把剑,谁就将成为不列颠的至高王.",
    "fter Uther’s death, the kingdom became unstable, facing attacks from the Saxons and internal squabbling. One day, a magnificent sword embedded in a rock appeared in London. Reputed as a wise man, Merlin declared that whoever succeeded in withdrawing the sword from the stone would become the High King of Britain.": "乌瑟死后,王国动荡不安,既遭受撒克逊人的进攻,内部也纷争不断.一天,一柄插在岩石中的华美长剑出现在伦敦.以智慧闻名的梅林宣称,谁能从石中拔出这把剑,谁就将成为不列颠的至高王.",
    "After Uther's death, the kingdom became unstable, facing attacks from the Saxons and internal squabbling. One day, a magnificent sword embedded in a rock appeared in London. Reputed as a wise man, Merlin declared that whoever succeeded in withdrawing the sword from the stone would become the High King of Britain.": "乌瑟死后,王国动荡不安,既遭受撒克逊人的进攻,内部也纷争不断.一天,一柄插在岩石中的华美长剑出现在伦敦.以智慧闻名的梅林宣称,谁能从石中拔出这把剑,谁就将成为不列颠的至高王.",
    "fter Uther's death, the kingdom became unstable, facing attacks from the Saxons and internal squabbling. One day, a magnificent sword embedded in a rock appeared in London. Reputed as a wise man, Merlin declared that whoever succeeded in withdrawing the sword from the stone would become the High King of Britain.": "乌瑟死后,王国动荡不安,既遭受撒克逊人的进攻,内部也纷争不断.一天,一柄插在岩石中的华美长剑出现在伦敦.以智慧闻名的梅林宣称,谁能从石中拔出这把剑,谁就将成为不列颠的至高王.",
}

MANUAL_TRANSLATIONS.update(INTRO_STORY_TRANSLATIONS)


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
