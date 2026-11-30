---
name: zima-write-web-story
description: Use when 用户要按卷章纲新写或续写中文小说、审读或局部润色现有片段、按约束重写正文、做跨章跨卷终审、检查红线与角色认知，或迁移小说正文流水线。
---

# zima-write-web-story

## 核心原则

1. 正式正文从本书唯一已验收的 `active` 包开写。缺章纲或硬事实时，定向补证或反馈上游。
2. 初稿用 `human-writing` 写人物行动、对白与选择，润色用 `humanizer-zh` 改表达，保护既定事实和读者获知信息的时点。
3. 按[审查档位](references/package-lifecycle.md#审查档位)和本章风险安排逐章核对与批末审查。
4. [章卡](references/execution-modes-and-feedback.md#填写章卡)逐项区分硬点、候选和缺证。主 agent 在批末对最终修订终审，接受后入账。
5. 依据本书配置使用文风、连载参数和查找路径。成稿按[正式单章字数](references/package-lifecycle.md#正式单章字数)实测。

## 进入当前任务

正式批次读项目规则、当前入口、本书配置与最近章卡。零正文用已审规划及初始状态；接管旧稿先核已接受实绩。中断时从有效卡或旧报告所指修订接续。

首次开写按[文风模块选用](references/wiki-routing.md#文风模块选用)结合大纲、章纲、执行卡及样文落实书级声音。选定后随包传递，续章沿用。只有标签或待定时先补选并重验。知识库与表达技能分别从 `knowledge_base_root`、`expression_skill_dirs` 定位。

## 按需读取

| 任务 | 读取 |
| --- | --- |
| 已有稿范围、首批/接管材料、上下游权限 | [交接契约](references/handoff-contract.md) |
| 包元数据、状态、候选分级、失效和批末完成判断 | [包生命周期](references/package-lifecycle.md) |
| 填章卡、留断点、追漏检 | [章卡与反馈](references/execution-modes-and-feedback.md) |
| 开写、L1/L2/L3、字数与回报、终审 | [正文工作流](references/workflow.md)、[质量门](references/quality-gates.md) |
| 角色职责、独立 checker 四项输入、自审退路 | [角色契约](references/agent-contracts.md) |
| 缺证回读、旧项目恢复 | [工作集与恢复](references/context-and-drift-protocol.md) |
| 相邻场读来相似、揭晓时点 | [场景审读与盲读](references/scene-review.md) |
| 初稿和润色表达、外部技能定位与兜底 | [表达分工](references/expression-skills.md)、[初稿适配](references/human-writing-fiction.md)、[润色适配](references/humanizer-zh-fiction.md) |
| 首次选文风、换风格或补技法 | [知识库路由](references/wiki-routing.md) |
| Codex、Claude Code 或 Cursor 的角色与路径 | [三端配置](references/three-terminal-setup.md) |

## 边界与例外

缺卷章纲或须改关键因果、动机、次序、规则、伏笔窗口时交主审反馈上游 `zima-scroll-rod-and-chapter-outline`。授权内动作、对白与细节可设计。只审、局部润色与片段重写沿用原稿范围和声音，免建全书配置、历史报告与整章字数验收。

日常读当前章与必要前文；缺硬事实、结构偏离、卷界时定向回读，全书审查覆盖获准全范围。项目材料可合并，不适用标 `N/A` 和理由。仅实际引用的通用资源缺失属打包问题。技法借结构、节奏和调度，保留本书原有人物与声音，避免照搬原句、专名或桥段。
