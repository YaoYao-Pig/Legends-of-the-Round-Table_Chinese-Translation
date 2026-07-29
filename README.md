# Legends of the Round Table 中文补丁

这是《Legends of the Round Table》的简体中文补丁，面向 Steam 版 Windows 用户。

补丁基于 BepInEx 和 XUnity Auto Translator，不修改游戏本体文件。下载 Release 里的压缩包，解压到游戏目录即可使用。

## 下载

打开本仓库右侧的 Releases，下载最新的：

```text
LotRT_Chinese_Translation_v*.zip
```

## 安装

1. 退出游戏。
2. 打开游戏安装目录，也就是 `Legends of the Round Table.exe` 所在的文件夹。
   Steam 默认路径类似：

   ```text
   SteamLibrary\steamapps\common\Legends of the Round Table
   ```

3. 把压缩包里的内容解压到这个目录。
4. 如果系统提示合并文件夹或覆盖文件，选择同意。
5. 启动游戏。

第一次启动可能会比平时慢一点，BepInEx 会根据本机游戏文件生成兼容程序集。补丁已经内置本游戏所用 Unity 2020.3.49 的基础程序集，这一步不需要联网；生成完成后，之后启动会恢复正常。

## 快捷键

补丁使用 XUnity Auto Translator，常用快捷键如下：

```text
Alt + T  切换中文/原文
Alt + R  重新加载翻译文件
Alt + 0  打开/关闭翻译插件面板
```

如果你正在游戏里更新了翻译文件，可以先试试 `Alt + R`，不用每次都重启。

## 当前状态

目前主要覆盖：

- 菜单和系统 UI
- 战斗公式、挑战说明、属性和状态
- 道具、技能、职业、荣耀点等说明文本
- 大部分已抽取的剧情对白、事件文本和故事页文本

文本是机翻初稿加人工术语修正，能玩，但还不是最终润色版。遇到明显错译、漏译或排版问题，可以在 Issues 里发截图和出现位置。

## 维护翻译

维护用脚本放在 `tools` 目录。常用流程见：

```text
docs/translation-pipeline.md
docs/llm-review-workflow.md
```

术语表在 `glossary/terms.csv`。改术语后建议重新跑清洗脚本，再进游戏截图检查。

## 已知问题

- 少数长段剧情对白还会有机翻味。
- 个别 UI 原本给英文留的空间很窄，中文可能会显得拥挤。
- 游戏本身有花体首字母和特殊富文本标签，已经做了兜底处理，但如果遇到异常大字或标签露出，请截图反馈。

## 启动报错

如果控制台出现 `Could not load file or assembly 'UnityEngine.CoreModule'`，说明你装的是 `v0.1.3` 或更早的包，首次启动时基础程序集没有下载成功。

1. 退出游戏。
2. 下载 `v0.1.4` 或更新版本，重新解压到游戏根目录并同意覆盖。
3. 再启动一次，首次生成可能需要几分钟。

如果更新后仍然报错，可以先删除 `BepInEx\interop` 文件夹，再重新解压最新版并启动。不要删除游戏本体文件。

## 卸载

如果只装了这个补丁，可以删除这些文件和文件夹：

```text
BepInEx
dotnet
winhttp.dll
doorstop_config.ini
.doorstop_version
arialuni_sdf_u2019
```

如果你还装了其他 BepInEx 插件，不要直接删除整个 `BepInEx` 文件夹。只删除本补丁相关的翻译文件和配置即可。

## 包含的第三方组件

Release 包会自动打入以下组件：

- BepInEx 6 IL2CPP
- Unity 2020.3.49 基础程序集
- XUnity Auto Translator
- XUnity Resource Redirector
- TextMeshPro 中文 fallback 字体资源

这些组件版权归各自项目所有。本仓库不包含游戏本体，也不分发游戏资源。
