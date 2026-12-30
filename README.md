# Elemental Skills Lite

[English](README.en.md) · [决策示例](example/research/2026-12-30-size.md) · [MIT](LICENSE)

给 Codex 的三个技能。英文指令，默认用中文讨论、写文档和回复。项目自己维护原则与指标。比如有人提议给搜索加缓存，先看能否容忍旧结果，再量延迟和数据新鲜度，最后决定是否上线。

| 技能 | 适用问题 | 上游 → Lite（tokens） |
|---|---|---:|
| [design-principles](skills/design-principles/SKILL.md) | 两个方案都合理时优先保什么？ | 1451 → 357 |
| [project-goals](skills/project-goals/SKILL.md) | 目标值、基线和不能恶化的指标是什么？ | 1382 → 359 |
| [empirical-research](skills/empirical-research/SKILL.md) | 哪个小实验足以推翻假设？ | 1737 → 482 |

## 安装与试用

需要 Git 和 Python 3.10+。Windows 用 python，macOS / Linux 可将 python 换为 python3。安装器只依赖标准库，已在 Windows 实测。

```sh
git clone https://github.com/Hespethorn/elemental-skills-lite.git
cd elemental-skills-lite
python install.py
python -X utf8 skills/project-goals/scripts/elemental.py check example --strict --as-of 2026-12-30
```

默认安装到 ~/.codex/skills，设置 CODEX_HOME 时使用其 skills 子目录。任一同名目录存在就停止。只想试用可改用 python install.py --dest ./trial，手动调用检查器即可。自定义位置或非 PowerShell 环境请将指令里的脚本路径换为实际路径。卸载时仅移走本次安装的三个技能目录。

在项目中新开 Codex 会话，试试下面两条指令。

> 用 $design-principles 和 $project-goals 读取项目，起草原则和可测目标。标明缺失的基线，先给我审阅。

> 用 $empirical-research 检查搜索缓存是否值得做。先写下什么结果会让你放弃方案，再做最小验证。

[示例](example/)用本仓库的文件长度实验展示三个文件如何配合。保留模板英文字段和编号。检查器只检查结构和引用等规则，无法验证实验真实性。示例日期固定以避免基线过期警告，真实项目请使用当前日期。

## 复现数据

三份完整 SKILL.md 合计 4570 → 1198（减少 73.8%），其中 description 值单独计数 214 → 58。按 UTF-8 读取、统一 LF，包含文件头。未计模板、工具输出、会话和模型回复。没有测量账单、自动触发率或任务成功率。

```sh
python -m pip install tiktoken==0.9.0
git clone https://github.com/frankchu91/elemental-agent-skills.git ../elemental-upstream
git -C ../elemental-upstream checkout 0f5c49a581be891b50426ff5b3d81a0001ae62b2
python count.py ../elemental-upstream/skills skills
git diff --no-index --ignore-space-at-eol ../elemental-upstream/tools/elemental.py skills/project-goals/scripts/elemental.py
```

count.py 使用 o200k_base，首次加载编码可能联网。三个目录各带一份相同检查器，可替换最后一条命令中的技能名逐一比较。

## 来源

灵感来自 [Lauren Tan 的原帖](https://x.com/poteto/status/2137630422595231887)。本项目基于 [Haobing Chu 的社区实现](https://github.com/frankchu91/elemental-agent-skills/tree/0f5c49a581be891b50426ff5b3d81a0001ae62b2) 独立改编，保留 MIT 许可和检查器，重写精简指令、翻译模板并加入安装与计数工具。与原作者无隶属关系。
