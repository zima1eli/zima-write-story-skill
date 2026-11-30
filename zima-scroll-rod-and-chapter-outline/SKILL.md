---
name: zima-scroll-rod-and-chapter-outline
description: Use when 用户要根据本书大纲初始化配套资料、写/优化卷纲章纲与章节技法包、安排伏笔回收、做规划/卷级/跨卷串联审查、更新进度，或规划首批/下一批。不要用于直接扩写小说正文。
---

# zima-scroll-rod-and-chapter-outline

## 核心原则

1. 先读项目入口、大纲、当前状态和作者要求，再按本书配置补查知识库技法。本书事实保存在小说项目中。
2. 关键规划条目标明来源性质，区分“大纲已定 / 本轮设计 / 待定 / 已接受正文实绩”。
3. 按作者要求的范围和深度拆纲。可直接扩写的章纲写清目标、阻力、必要条件、场景节拍、可写材料与技法落点，并标出关键章和回报点。
4. 接管旧稿时先核实接受证据。已接受正文是修订后续规划的事实基线，差异按 A/B/C/D 的实际影响裁决。
5. 交给正文写作时，用已验收执行包传递本书事实、选定文风和执行要求。版本及入口遵守[执行包生命周期](references/package-lifecycle.md)。

## 按需读取 references

只读取当前任务需要的文件：

| 任务 | 读取 |
|------|------|
| 初始化本书、配置文风、执行档位、连载参数与路径、判断资料适用性和成熟度 | [项目初始化](references/project-initialization.md) |
| 新建/优化卷纲、章纲、技法包 | `references/planning-harness.md`、`references/workflow.md`、`references/wiki-methodology-routing.md`、`references/quality-gates.md` |
| 既有正文接管、卷级接口卡、本批输入包 | `references/planning-harness.md`、`references/handoff-contract.md` |
| 卷末单卷审查、跨卷串联审查、更新进度 | `references/planning-harness.md`、`references/review-and-progress.md`、`references/quality-gates.md` |
| 吸收下游反馈、生成或修订执行包、验收首批与续批、收尾 | [交接契约](references/handoff-contract.md)、[执行包生命周期](references/package-lifecycle.md) |
| 安装或同步到三端 | `references/three-terminal-setup.md` |

## 边界与例外

- 项目入口包括 `AGENTS.md`、`00-CURRENT.md`、`PROJECT_PROGRESS.md` 或等价文件，按范围取用红线、项目 memory、伏笔、状态、风险和审查记录。外部只查配置知识库的 `wiki/`，不取 `raw/` 原文，不访问 `zima-ai`。
- 卷纲安排目标、阻力、情绪阶梯、代价和回报。章纲与技法服务具体场景，可写材料用动作、物象等短条目；正文段落、完整对白和润色由下游负责。
- 审查指出具体卷章、问题、影响和修法。变动卷级目标、关键动机、重大伏笔窗口须先修订对应规划。
- 通过项目交接包衔接 `zima-write-web-story`，双方独立安装、按需读本端规则。下游写手用 `human-writing` 起草，润色员用 `humanizer-zh` 修改已有稿件。
