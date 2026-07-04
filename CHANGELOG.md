# 更新记录

## v0.1.2

- 继续补跑离线翻译缓存，Dialogue/ORK 抽取候选在 2500 字符上限内已全部生成预置翻译。
- 扩展 Dialogue 抽取字段，补入 `TexteRoman`、冒险简介、冒险名称等此前漏掉的故事页文本。
- 增加 LLM 审校与人工确认流程：生成审校队列、调用 OpenAI 兼容接口润色、人工批准后写回 `_ManualFixes.txt`。
- 扩充术语表，补充 `Mounted`、`Slash`、`Thrust`、`Narrator`、`Glory Point` 等高频术语。
- 清洗规则增加 ORK `#text.*` 标签保护，并修正 Mounted/Slash/Thrust 相关高频错译。

## v0.1.1

- 提高单条运行时翻译长度上限，长故事页不再因为超过 200 字符被跳过。
- 补入序章第一页及花体首字母拆分后的预置翻译。

## v0.1.0

- 初始发布。
- 接入 BepInEx + XUnity Auto Translator。
- 加入 TextMeshPro 中文 fallback 字体，减少缺字方块。
- 预置 I2、ORK、Dialogue 抽取文本翻译。
- 修正常见术语：`AD.`、`Margin`、`Bonus`、`Malus`、`Total` 等。
- 修正暂停菜单花体首字母拆分导致的错译。
- 增加 TMP/ORK 标签清洗，避免 `<sprite>`、`#text.bold` 等标记被翻坏。
