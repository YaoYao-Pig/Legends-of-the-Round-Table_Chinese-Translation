# v0.1.2

这一版主要补齐离线预置翻译，尤其是剧情数据库和羊皮纸故事页文本。也加入了维护用的 LLM 审校流程，后续可以按批次润色机翻结果，再人工确认写回。

安装方法：下载 `LotRT_Chinese_Translation_v0.1.2.zip`，解压到游戏根目录，和 `Legends of the Round Table.exe` 放在同一层。

主要变化：

- 补跑 Dialogue/ORK 离线翻译，2500 字符内的抽取候选已全部缓存。
- 新增 `TexteRoman`、冒险简介、冒险名称等故事页文本抽取。
- 修正 Mounted、Slash、Thrust、Narrator 等高频错译。
- 增加 `docs/llm-review-workflow.md` 和配套工具脚本，方便后续人工审校。

常用快捷键：

```text
Alt + T  切换中文/原文
Alt + R  重新加载翻译文件
Alt + 0  打开/关闭翻译插件面板
```

本版本包含 BepInEx、XUnity Auto Translator、Resource Redirector 和中文字体资源，不需要额外安装插件。
