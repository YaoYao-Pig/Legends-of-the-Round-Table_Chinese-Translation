# v0.1.3

这一版主要修 tooltip。部分提示框会把英文按渲染后的行拆开，旧机翻就跟着一行一行硬翻，中文显示很碎。这版给常见 tooltip 补了短版离线译文，也给运行时半行缓存加了兜底。

安装方法：下载 `LotRT_Chinese_Translation_v0.1.3.zip`，解压到游戏根目录，和 `Legends of the Round Table.exe` 放在同一层。

主要变化：

- `Group Money` 改为更短的“队伍零用钱”说明。
- `Cowardice Gauge` 改为“怯懦槽”，说明文字压短。
- 修正 `Heart State` 为“心境”，`Selected group money` 为“所选队伍零用钱”。
- 审校工具会优先挑出运行时半行缓存，方便后续继续处理类似 tooltip。

常用快捷键：

```text
Alt + T  切换中文/原文
Alt + R  重新加载翻译文件
Alt + 0  打开/关闭翻译插件面板
```

本版本包含 BepInEx、XUnity Auto Translator、Resource Redirector 和中文字体资源，不需要额外安装插件。
