# 表达阶段主用 skill 分工

| 阶段 | 主用 skill | 本地适配与兜底 |
| --- | --- | --- |
| 初稿 | `human-writing` 的虚构写作部分。让人物带着目标行动和说话，按视角安排细节，分配场景与概述 | [human-writing-fiction.md](human-writing-fiction.md) |
| 润色 | `humanizer-zh` 的编辑约束、模式清单与交付前核对。保留信息、确定程度和作者声音，定点改表达 | [humanizer-zh-fiction.md](humanizer-zh-fiction.md) |

## 解析顺序

主 agent 分别定位两个外部技能，在本批已有记录或限定任务交付中注明实际来源、版本或可复查位置。

1. 本书已配置 `expression_skill_dirs` 时，依次查各目录的 `<name>/SKILL.md`，相对路径按小说项目根解析。会话已暴露同一副本时可直接加载。
2. 字段未配置时，先看会话可用的同名 skill，再查默认用户目录 `C:\Users\ai\.agents\skills`（其他主目录可用 `~/.agents/skills`）。
3. 指定位置找不到某一项时，使用上表该项的本地兜底，注明实际文件及“使用兜底，未加载外部 skill”。另一个技能仍按其实际可用情况解析。

## 小说中的用法

初稿先读初稿适配的“适用与优先级”和“写前与初稿：正向生成”；润色读润色适配及初稿适配的“初稿后润色：保留有效部分再修改”。初稿提前套删除清单容易压掉必要过程；润色借用初稿的扩张自由容易改剧情。动作归属、否定范围、喻体和视角内判断等句内问题，在润色阶段按[句内关系核对](humanizer-zh-fiction.md#句内关系核对)按需细读，初稿不提前套用。

外部 skill 的一般标点、纠正句、排比约束和 31 条润色模式依小说语境判断。作者声音取本书已接受正文、已选模块及明确要求。外部示例、网络回答和新闻语域不能设定本书的题材、禁词、应保留的句式或标点密度。强去 AI 味也应保住角色说话方式、事件次序、动机、规则、道具实态、伏笔与知情窗口；冲突意见交主审。

已有稿按[授权范围](handoff-contract.md)只审、定点润色或重写。主审验收要引原句，说明关键选择、必要过程、人物声音及读者知情有何改变。相邻场景读来雷同时用[场景审读](scene-review.md)定位。事实与覆盖审查由 checker 完成。

## 来源与许可

`human-writing` 源自 KKKKhazix/human-writing，见[适配记录](../third-party/human-writing/SOURCE.md)与 [MIT 许可](../third-party/human-writing/LICENSE)。`humanizer-zh` 源自 op7418/Humanizer-zh，见[适配记录](../third-party/humanizer-zh/SOURCE.md)与 [MIT 许可](../third-party/humanizer-zh/LICENSE)。外部安装项的实际版本以其本机目录为据。
