![Elemental Skills Lite · 三份 SKILL.md 长度对比](cover.png)

[English](README.en.md) · [下载 v1.0.0](https://github.com/Hespethorn/elemental-skills-lite/releases/tag/v1.0.0) · [知乎案例](https://zhuanlan.zhihu.com/p/2121640263915520098) · [掘金指南](https://juejin.cn/post/7724904108817874971) · [MIT](LICENSE)

**Elemental Skills Lite** 是面向 Codex 的三项开源技能。设计原则约束方案选择，项目目标定义验收指标，研究记录通过稳定编号关联决策证据。技能采用英文指令，默认使用中文模板和中文回复。

## 免安装验证

下载并解压发行包，在根目录执行 `python demo.py`。需要 Python 3.10+，无需 API 密钥、模型调用或第三方依赖。

脚本先检查[完整案例](example/)，随后在临时副本中将目标编号 G1 改为未定义的 G999。第一次检查应通过，第二次应报告未知编号。最后出现 `Demo passed` 表明两项结果均符合预期。原文件保持不变。检查器验证引用关系，实验结论仍需结合原始数据复核。

| 技能 | 职责 | 上游 → Lite（tokens） |
|---|---|---:|
| [design-principles](skills/design-principles/SKILL.md) | 明确冲突条件、取舍规则和排除依据 | 1451 → 357 |
| [project-goals](skills/project-goals/SKILL.md) | 记录实测基线、目标值、约束和测量方法 | 1382 → 359 |
| [empirical-research](skills/empirical-research/SKILL.md) | 以最小可行实验检验假设并记录结论 | 1737 → 482 |

## 安装与试用

需要 Git 和 Python 3.10+。Windows 用 python，macOS / Linux 可将 python 换为 python3。安装器只依赖标准库，已在 Windows 实测。

```sh
git clone https://github.com/Hespethorn/elemental-skills-lite.git
cd elemental-skills-lite
python install.py
python -X utf8 skills/project-goals/scripts/elemental.py check example --strict --as-of 2026-12-30
```

默认安装到 ~/.codex/skills，设置 CODEX_HOME 时使用其 skills 子目录。任一同名目录存在就停止。隔离安装可使用 python install.py --dest ./trial，手动调用检查器即可。自定义位置或非 PowerShell 环境请将指令里的脚本路径换为实际路径。卸载时仅移走本次安装的三个技能目录。

在项目中新开 Codex 会话，可依次执行以下指令。

> 用 $design-principles 和 $project-goals 读取项目，起草原则和可测目标。标明缺失的基线，提交负责人审阅。

> 用 $empirical-research 检查搜索缓存是否值得做。预先定义否决条件，再执行最小验证。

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

