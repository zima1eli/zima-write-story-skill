# 三端角色与执行路径

Codex、Claude Code、Cursor 共用[角色契约](agent-contracts.md)，按[档位与章卡](execution-modes-and-feedback.md)保存证据。一个角色是否单独委派按实际能力记录。

## 安装与材料

| 角色 | Codex | Claude Code | Cursor |
| --- | --- | --- | --- |
| content-writer | `.codex/agents/content-writer.toml` | `.claude/agents/content-writer.md` | `.cursor/rules/zima-content-writer.mdc` |
| polisher | `.codex/agents/polisher.toml` | `.claude/agents/polisher.md` | `.cursor/rules/zima-polisher.mdc` |
| outline-checker | `.codex/agents/outline-checker.toml` | `.claude/agents/outline-checker.md` | `.cursor/rules/zima-outline-checker.mdc` |

安装文件取自 `templates/codex/agents/`、`templates/claude/agents/` 或 `templates/cursor/rules/` 的对应文件。维护职责时修改 `templates/source/` 中对应角色正文并运行生成脚本，校验三端生成物。Cursor 规则按角色启用。

主 agent 固定实际可读的 `skill_root`、`contract_path`，据此解析源技能的 references。项目路径单独解析：`profile_path`、`current_entry_path`、`execution_package_path`。相对路径不从客户端临时目录猜测。受客户端文件权限限制时，给相应角色提供带版本和来源的可读副本。沿用项目的进度位置，不改用户全局记忆。

- writer、polisher 接收本书已定模块名、来源、适用范围和本章写法。各自主用的外部技能按 [expression-skills.md](expression-skills.md) 解析，本地兜底及实际使用版本留在该档证据里。
- 派 checker 时用全新上下文。静态角色规则可随角色装载；运行时书稿材料严格按[四项派发清单](agent-contracts.md#outline-checker)提供。只有本地顺序执行能力时，在独立的审查阶段核事实并记“自审”。不用三端模板的存在推断已实际委派。
- 文风库、人物表和执行包属于具体项目。模板已安装但项目尚未生成某项材料时，依[交接契约](handoff-contract.md)定向补证或记不适用。

## 验证

检查目标文件名、元数据、角色正文与单一来源相符，并确认真实契约和书稿路径可读。要验证客户端已加载，须在该客户端用小型任务查看实际执行方式、修改后的正文、与档位相符的章卡及修订证据。结构检查与运行验证分别记结果。
