# 技能精简实验

## Project goals 项目目标

### G1 — 缩短三份技能说明

- **Metric:** 三份 SKILL.md 的 o200k_base token 总数
- **Baseline:** 4570（2026-12-30，上游 0f5c49a）
- **Target:** 示例验收线为首版合计低于 1500
- **Guardrail:** 三份检查器与上游逐字节一致（统一换行后），且示例严格校验零错误、零警告
- **Method:** 按 README 运行 count.py、比较脚本并执行 check --strict
