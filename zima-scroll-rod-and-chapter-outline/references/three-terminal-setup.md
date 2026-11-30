# 三端通用安装说明

本 skill 的源目录是包含当前 `SKILL.md`、`references/` 和安装脚本的目录。以实际检出位置为准，不把某本小说的项目资料放进源目录。

同一份内容应同步到 Codex、Claude Code、Cursor 三端。不要只改其中一个副本。

## 目标目录

以某个小说项目根目录 `PROJECT_ROOT` 为例：

```text
PROJECT_ROOT/
├── .agents/skills/zima-scroll-rod-and-chapter-outline/   # Codex
├── .claude/skills/zima-scroll-rod-and-chapter-outline/   # Claude Code
└── .cursor/skills/zima-scroll-rod-and-chapter-outline/   # Cursor
```

每个目录都应包含：

```text
SKILL.md
CHANGELOG.md
references/
evals/
scripts/
```

`references/` 包含本 skill 本地的 [执行包生命周期](package-lifecycle.md)、[项目初始化](project-initialization.md)、[规划说明](planning-harness.md)和[交接契约](handoff-contract.md)。三端复制完整目录，安装后可单独使用；本书资料放在项目已有文档中。

## 手工复制

PowerShell 示例：

```powershell
$src = (Get-Location).Path  # 在本 skill 源目录运行
$project = "D:\your\novel-project"

Copy-Item -Recurse -Force $src (Join-Path $project ".agents\skills\zima-scroll-rod-and-chapter-outline")
Copy-Item -Recurse -Force $src (Join-Path $project ".claude\skills\zima-scroll-rod-and-chapter-outline")
Copy-Item -Recurse -Force $src (Join-Path $project ".cursor\skills\zima-scroll-rod-and-chapter-outline")
```

## 脚本复制

在 skill 源目录运行：

```powershell
powershell -ExecutionPolicy Bypass -File scripts/install-three-terminal-skills.ps1 -ProjectRoot "D:\your\novel-project"
```

此命令默认安装上游。仓库中上下游源目录并列时，可加 `-SkillName zima-write-web-story` 安装正文 skill，三个安装目录都使用带连字符的技能标识。两个 skill 可以分开安装。

旧版正文可能装在客户端的 `skills/zima-write-web story/`，其入口名与新版相同。安装器会先查三个客户端；任一旧目录仍有 `SKILL.md`，本次安装即在复制前停止，`-Force` 也适用。迁移时先将旧安装完整备份至三个客户端的技能目录之外，再退出旧入口；比对并保留书内定制，安装后逐端核实只有 `skills/zima-write-web-story/SKILL.md` 提供该技能。

已有同名安装默认跳过。`-Force` 可覆盖同名源文件并保留目标中独有的文件。小说项目有定制时先生成到空临时项目，再逐项比对合并。正文 skill 的运行时角色文件按其三端安装说明分别放入项目角色目录。

## 三端调用口径

| 端 | 调用方式 |
|----|----------|
| Codex | 用户说“写卷纲/章纲/根据大纲拆章节/规划下一卷”时触发本 skill |
| Claude Code | 在项目内由 `.claude/skills/` 发现；需要时直接点名 `zima-scroll-rod-and-chapter-outline` |
| Cursor | 在项目内由 `.cursor/skills/` 或规则系统读取；可在提示中写“按 zima-scroll-rod-and-chapter-outline 做卷纲/章纲” |

## 同步检查

更新后检查三端副本是否一致：

```powershell
$name = "zima-scroll-rod-and-chapter-outline"
$project = "D:\your\novel-project"

Get-FileHash "$project\.agents\skills\$name\SKILL.md"
Get-FileHash "$project\.claude\skills\$name\SKILL.md"
Get-FileHash "$project\.cursor\skills\$name\SKILL.md"
```

三端 hash 应一致。若不一致，以源目录为准重新复制。

以上是入口文件示例。实际同步时逐文件比较路径和 SHA256，包含本端生命周期副本、其余 references、evals 和安装脚本。

维护者只编辑上游生命周期源，再从仓库根运行 `python -X utf8 scripts/sync-package-lifecycle.py`。使用 `python -X utf8 scripts/verify_repository.py --self-test` 核对下游副本逐字节相等以及模板与源一致。
