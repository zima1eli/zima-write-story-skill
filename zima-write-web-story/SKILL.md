---
name: zima-write-web-story
description: Use when 用户要按卷章纲新写或续写中文小说、审读或局部润色现有片段、按约束重写正文、做跨章跨卷终审、检查红线与角色认知，或迁移小说正文流水线。
---

# zima-write-web-story

## 核心原则

1. 正式正文从本书唯一已验收的 `active` 包开写。缺章纲或硬事实时，定向补证或反馈上游。
2. 初稿用 `human-writing` 写人物行动、对白与选择，润色用 `humanizer-zh` 改表达，保护既定事实和读者获知信息的时点。
3. 按档位逐章留卡，标准档默认独立 checker，关键章深审、批末横向审查。
4. 章内新增事实记为候选，由主 agent 在批末对最终修订统一终审，接受后入账。
5. 依本书配置选择档位、文风、连载参数和查找路径。每个正式单章至少 3000 字，本书可调高。

## 进入当前任务

先确认是新写/续写、只审、局部润色还是明确重写。正式批次读项目规则、当前入口、本书配置与最近章卡（中断时可能是临时卡）。零正文首批依据已审规划和初始状态验包；已有正文先接管有效实绩。不确定恢复位置时按卡上的正文修订和下一动作接续。

首次写本书，读大纲的基调、人物与 POV，读当前章纲、执行卡及已接受样章。文风待定时从本书配置的 `knowledge_base_root` 查实际模块页，记模块名、来源/版本、本章具体写法。无可用库或合适模块、作者又未选定时，用本章同一场面讨论两三种写法，定下再起稿。续章复用有效记录；若只有标签或“待定”，补定、重验后开写。外部表达技能按 `expression_skill_dirs` 路由。库根与搜索路径的默认值见对应参考。

## 按需读取

| 任务 | 读取 |
| --- | --- |
| 已有稿范围、首批/接管材料、上下游权限 | [交接契约](references/handoff-contract.md) |
| 包元数据、状态、候选分级、失效和批末完成判断 | [包生命周期](references/package-lifecycle.md) |
| 选轻量/标准/严格、填章卡、留临时断点、处理漏检 | [档位和章卡](references/execution-modes-and-feedback.md) |
| 开写、L1/L2/L3、字数与回报、终审 | [正文工作流](references/workflow.md)、[质量门](references/quality-gates.md) |
| 角色职责、独立 checker 四项输入、自审退路 | [角色契约](references/agent-contracts.md) |
| 缺证回读、旧项目恢复 | [工作集与恢复](references/context-and-drift-protocol.md) |
| 相邻场读来相似、揭晓时点 | [场景审读与盲读](references/scene-review.md) |
| 初稿和润色表达、外部技能定位与兜底 | [表达分工](references/expression-skills.md)、[初稿适配](references/human-writing-fiction.md)、[润色适配](references/humanizer-zh-fiction.md) |
| 首次选文风、换风格或补技法 | [知识库路由](references/wiki-routing.md) |
| Codex、Claude Code 或 Cursor 的角色与路径 | [三端配置](references/three-terminal-setup.md) |

## 边界与例外

上游 `zima-scroll-rod-and-chapter-outline` 按本书大纲生成项目配置、规划和配套材料。缺卷章纲时反馈相应范围，已授权的动作、对白与细节可自行设计；关键因果、动机、顺序、世界规则和伏笔窗口的更改交主审裁决。只审、局部润色和明确授权的片段重写沿用已有稿的范围与声音，不要求先建全书配置、补造四阶段或凑足整章字数。仅交作者允许的结果。

日常批次用当前章与必要前文，缺硬事实、结构偏离或卷界时定向回读。全书审查按用户授权的全部范围执行。项目材料可合并、无关项可注明 `N/A` 和理由；只有实际引用的通用资源缺失才属打包问题。技法取结构、节奏和场面调度，不复制原句、专名或可识别桥段。
