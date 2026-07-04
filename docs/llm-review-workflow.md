# LLM 与人工审校流程

这套流程用于把已有机翻过一遍大模型，再交给人确认。它不会直接改 seed 文件，只有人工标记通过的条目才会写进 `_ManualFixes.txt`。

## 1. 生成审校队列

在仓库根目录运行：

```powershell
python tools\build_llm_review_queue.py --min-score 3
```

输出：

```text
review\llm_review_queue.csv
```

脚本会优先挑这些条目：

- 长剧情或长说明
- 占位符、富文本标签疑似被改坏
- 中文里残留英文
- 常见错译，比如 AD.、Margin、Bonus、Malus、Mounted、Slash or Thrust
- 短 UI 文本明显过长

## 2. 调用 LLM 润色

使用 OpenAI 兼容的 Chat Completions 接口。环境变量：

```powershell
$env:LLM_API_KEY = "你的 key"
$env:LLM_MODEL = "模型名"
$env:LLM_BASE_URL = "https://api.openai.com/v1"
```

如果服务商就是 OpenAI，也可以只设置 `OPENAI_API_KEY`，但仍建议显式设置 `LLM_MODEL`。

先小批量试跑：

```powershell
python tools\run_llm_review.py --limit 50
```

输出：

```text
review\llm_suggestions.csv
```

不用 API 时可以测试文件流程：

```powershell
python tools\run_llm_review.py --dry-run --limit 10
```

## 3. 人工确认

打开 `llm_suggestions.csv`，主要看这几列：

```text
source
current_zh
suggested_zh
status
review_note
```

确认可用的条目，把 `status` 改成：

```text
approved
```

如果想覆盖 LLM 结果，可以新增一列：

```text
approved_zh
```

脚本会优先使用 `approved_zh`，没有这一列或内容为空时才使用 `suggested_zh`。

## 4. 写回手工修正

```powershell
python tools\apply_review_decisions.py
python tools\sanitize_xunity_translations.py
```

写回目标：

```text
package_overlay\BepInEx\Translation\zh-CN\Text\_ManualFixes.txt
```

把包安装到游戏目录后，进游戏按 `Alt + R` 热重载；如果改了配置项，就重启游戏。

## 术语表

术语表在：

```text
glossary\terms.csv
```

新增术语后不用改脚本，下一次跑 LLM 会自动带上。术语表越稳，LLM 输出越少跑偏。
