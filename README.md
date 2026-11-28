# PigeonChu Research Agent Skills

面向科研与系统工程场景的通用 Agent Skills 仓库，遵循标准 `skills/<name>/SKILL.md` 结构，不绑定特定 Agent Harness，可在各类支持 Agent Skills 的编程助手中复用。

> [!NOTE]
> **适用范围声明**：本 skills 仓库是根据个人的实际科研过程中总结出来的，主要是面向 AI/计算机/集成电路等领域科研和代码编程，其他领域不一定有效。`skills` 目录会随着个人实际的使用过程中不断新增与完善，也欢迎大家测试并提出有用的建议和想法。

## 1. 目的

整理并开源本仓库主要出于三个实际需求：

1. **减少重复劳动**：在 AI 时代尽可能减少模式化、重复繁杂的文字整理与画图工作；
2. **让 AI 说人话**：约束 AI 的表达习惯与排版风格，提升人机协作与对齐的效率；
3. **提升大型代码项目开发能力**：通过规范的多 Agent 分工与上下文隔离，帮助 AI 胜任大规模代码工程，避免频繁上下文压缩与注意力分散。

基于此，本仓库将个人在科研与工程实践中实际尝试有效的 Skill 进行了系统整理。

## 2. Skill 设计原则

1. **简洁轻量**：采用渐进披露结构，每个主 `SKILL.md` 均控制在 **8 KB 以内**（详细对照表、绘图细则与校验脚本按需加载），尽量减少对上下文窗口的占用；
2. **用户导向**：涉及配色、信息密度、术语尺度等个性化选择时，优先从上下文与项目既有约定推断，仅对高影响未决项先向用户确认，避免盲目预设或重复打断。

## 3. Skills 介绍

| Skill | 主文件大小 | 核心用途 | 入口 |
| :--- | :---: | :--- | :--- |
| **`chinese-grant-writing`** | 7.8 KB | 写本子：可编辑 SVG 总图/子图设计、论文 PDF 无损矢量裁切、GB/T 国标合规检查与去 AI 味（含自动化校验脚本） | [SKILL.md](./skills/chinese-grant-writing/SKILL.md) |
| **`tech-doc-writing`** | 5.0 KB | 面向人类阅读的程序总体架构设计文档、代码说明文档与 Notion 技术文档写作与审校（含按需加载的 Notion 编辑规范） | [SKILL.md](./skills/tech-doc-writing/SKILL.md) |
| **`team-workflow`** | 4.5 KB | 大规模系统工程的多 Agent 协作工作流，让 Agent 像实际公司软件开发团队一样干活：主 Agent 任项目经理、空上下文 Subagent 负责根因分析与验证、结构化摘要交接、约束/经验/实验三类文档分离维护 | [SKILL.md](./skills/team-workflow/SKILL.md) |

## 4. 实测效果

| Skill | Codex + GPT 6 | Antigravity + Gemini (Neon) | 其他 |
| :--- | :--- | :--- | :--- |
| **`chinese-grant-writing`** | 未测试 | 效果好 | 未测试 |
| **`tech-doc-writing`** | 有效果，但有限 | 效果好 | 未测试 |
| **`team-workflow`** | 效果好（因为 Codex 默认没有 subagent） | 效果好 | 未测试 |

## 5. 使用方式

直接将本仓库地址发给你的 Agent，让它自动安装即可，例如：

```text
请帮我从 https://github.com/Jack-WC/PigeonChu-Research-Agent-Skills 安装其中的全部 Agent Skills（或指定安装 chinese-grant-writing / tech-doc-writing / team-workflow）。
```

## 6. 开源协议

本项目采用 [MIT License](./LICENSE) 开源。
