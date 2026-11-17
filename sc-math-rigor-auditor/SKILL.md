---
name: sc-math-rigor-auditor
description: 兼容旧名称的数学严谨性审查入口，用于简体版与繁体原稿的对照。数学规则统一由 math-rigor-auditor 维护；调用本入口固定选择 SC 模式。
---

# SC 数学审查兼容入口

本入口固定选择 SC 模式，报告语言和字段按该模式及用户指定执行。先读取[统一入口](../math-rigor-auditor/SKILL.md)、[共用数学规则](../math-rigor-auditor/references/common-review.md)和[SC 模式](../math-rigor-auditor/references/mode-sc.md)，再执行审查。

安装时必须把 `math-rigor-auditor` 与本目录放在同一 skills 父目录。若统一核心缺失，明确提示依赖缺失及需一起安装的目录，停止本次规则驱动审查；不退回已停止维护的规则或声称已完成。旧脚本和参考路径仅转发到统一核心，不再维护第二份审查逻辑。既有报告文件名、id 和 source 指纹不因入口改名而改变。
