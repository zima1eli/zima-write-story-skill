---
name: zima-scroll-rod-and-chapter-outline
description: Use when 用户要根据本书大纲初始化配套资料、写/优化卷纲章纲与章节技法包、安排伏笔回收、做规划/卷级/跨卷串联审查、更新进度，或规划首批/下一批。不要用于直接扩写小说正文。
---

# zima-scroll-rod-and-chapter-outline

## 核心原则

1. 从小说项目的入口、大纲、当前状态与作者要求开始。技法缺项才查本书配置的库。
2. 规划区分大纲已定、本轮设计、待定、已接受正文实绩。接管旧稿先核接受证据。
3. 按授权范围和深度拆纲。可写章纲须有目标、阻力、条件、节拍、材料与技法落点，标[风险](references/package-lifecycle.md#关键章判定)和回报。
4. 以接受实绩修订后续规划，按 A/B/C/D 处理实际偏差。
5. 开写用[已验收执行包](references/package-lifecycle.md)传递本书事实、文风和执行要求。

## 按需读取 references

只读取当前任务需要的文件：

| 任务 | 读取 |
|------|------|
| 初始化本书、配置文风、执行档位、连载参数与路径、判断资料适用性和成熟度 | [项目初始化](references/project-initialization.md) |
| 新建或优化卷章纲、验收施工图 | [规划流程](references/workflow.md)、[质量门](references/quality-gates.md)；缺技法时查[方法论路由](references/wiki-methodology-routing.md) |
| 既有正文接管、卷级接口卡、本批输入包 | `references/planning-harness.md`、`references/handoff-contract.md` |
| 卷末单卷审查、跨卷串联审查、更新进度 | `references/planning-harness.md`、`references/review-and-progress.md`、`references/quality-gates.md` |
| 吸收下游反馈、生成或修订执行包、验收首批与续批、收尾 | [交接契约](references/handoff-contract.md)、[执行包生命周期](references/package-lifecycle.md) |
| 安装或同步到三端 | `references/three-terminal-setup.md` |

## 边界与例外

- 项目入口如 `AGENTS.md`、`00-CURRENT.md`、`PROJECT_PROGRESS.md`。按需取项目 memory、红线、伏笔及状态记录。外部只用配置库的 `wiki/`，排除 `raw/` 和 `zima-ai`。
- 审查定位卷章、问题、影响与修法。动卷级目标、关键动机或重大回收窗口前先修规划。
- 可写材料用动作、物象等短条目。正文与完整对白交给独立安装的 `zima-write-web-story`，下游以 `human-writing` 起草、`humanizer-zh` 润色。
