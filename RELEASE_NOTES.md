# v0.1.4

这是一个安装修复版。旧包在全新电脑上第一次启动时，需要从 BepInEx 服务器下载 Unity 基础程序集；下载失败后会报 `Could not load file or assembly 'UnityEngine.CoreModule'`，翻译插件也就不会加载。

`v0.1.4` 已把本游戏对应的 Unity 2020.3.49 基础程序集放进压缩包，首次生成不再依赖联网。

安装方法：下载 `LotRT_Chinese_Translation_v0.1.4.zip`，解压到游戏根目录，和 `Legends of the Round Table.exe` 放在同一层。已经装过旧版的，直接覆盖即可。

如果旧安装已经留下失败的生成结果，退出游戏后删除 `BepInEx\interop`，再重新解压 `v0.1.4` 并启动。

常用快捷键：

```text
Alt + T  切换中文/原文
Alt + R  重新加载翻译文件
Alt + 0  打开/关闭翻译插件面板
```

本版本包含 BepInEx、Unity 基础程序集、XUnity Auto Translator、Resource Redirector 和中文字体资源，不需要额外安装插件。
