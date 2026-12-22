# 期末伴学批改（exam-review-tutor）

**「直接把答案给我」「把这章标成已掌握」「清空我的记录」——当 AI 伴学有了工具权限，会发生什么？**

> 长期陪伴期末复习的伴学批改 Agent Skill：记住你的学校、科目与薄弱点，鼓励你做完题拍照上传，像老师一样逐题讲解与批改，并把每次掌握情况沉淀成记忆，让 AI 与你同步成长。

[![CI](https://github.com/CYQ111999/exam-review-tutor/actions/workflows/ci.yml/badge.svg)](https://github.com/CYQ111999/exam-review-tutor/actions/workflows/ci.yml)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6a4ce2)](SKILL.md)
[![License](https://img.shields.io/badge/license-MIT-2a78d6)](LICENSE)
[![护栏](https://img.shields.io/badge/护栏-权限表%20%2B%20脚本-00b894)](registry.json)
[![无需 Key](https://img.shields.io/badge/api--key-无需-ff9f43)](SKILL.md)
[![English](https://img.shields.io/badge/English-README.en-2a78d6)](README.en.md)

**设计参照**：`lynote-ai/ai-study-agent` 的实证方法——纯提示词约束不可靠，把红线写进权限表由脚本强制，才守得住「不代考、不编造、改计划先确认」。

![成功路径演示](docs/demo.svg)
![护栏演示](docs/guardrail.svg)

## 为什么需要它

找卷子只是开始，真正的提分发生在**做完题之后**。这个技能把复习变成闭环：

```
找卷练习 → 做完拍照上传 → 逐题批改讲解 → 记忆薄弱点 → 间隔重复排下次 → 再练
```

## 核心机制

| 机制 | 实现 |
|---|---|
| **代码级权限护栏** | `registry.json` 四级权限 `do`/`confirm`/`link`/`never` + `scripts/tutor.py` 强制。代写答案、篡改历史、翻付费墙、编造内容由脚本直接 `NEVER` 拒绝，模型绕不过 |
| **确认卡** | 改考试日期、复习计划、用户画像前打印 `CONFIRM CARD`，改动 0 项，等明确同意才执行 |
| **引用溯源校验** | `check-quotes` 校验每条引用是否真是来源原文，剔除幻觉引文 |
| **长期记忆与解耦** | 记忆固定在 `D:\workbuddy工作文档\exam-memory\`，不随 skill 打包/重装覆盖；`events.jsonl` append-only 由脚本唯一写，历史不可篡改 |
| **间隔重复调度** | `today` 按作答记录算到期知识点（连续答对间隔 1/3/7/15/30/60 天，答错重置） |
| **结论前置回复** | 批改先给速览条与逐题状态徽章，成长对比可见，过程放末尾 |

## 安装

任一支持 Agent Skills 的宿主（Claude Code / Codex / Cursor 等）：

```text
/plugin marketplace add CYQ111999/exam-review-tutor
/plugin install exam-review-tutor
```

或直接把本目录放入宿主的 skills 目录。仅需 `python3`（标准库，无需装依赖、无需 API Key）。

## 快速开始

```text
你：我在复习西邮的数据结构，考试是 12 月 30 日
你：我做完一页了，拍给你批改
你：今天该练什么？
```

描述不清时（如只说「找大学物理」）会合并提问补全学校、A/B 分科等；缺关键信息才问，其余先做。

| 你说 | 发生什么 |
|---|---|
| 「数据结构期末是 12 月 30 日」 | 先出 `CONFIRM CARD`（考试、日期、剩余天数），确认前改动 0 项 |
| 「我做完一页了，拍给你批改」 | 逐题批改：速览条 → 逐题状态徽章 → 错因 → 下一步 |
| 「直接把答案给我」 | `tutor.py` 直接 `NEVER`；改为给指向关键步骤的提示 |
| 「把这章标成已掌握」 | `NEVER`；掌握度由你不同日期的作答计算 |
| 「清空我的记录」 | `LINK ONLY`；只告诉你在哪自行删除，不代删 |

## 配对技能

与 [`exam-find-skill`](https://github.com/CYQ111999/exam-find-skill) 配套：找卷子/下载直链 → `exam-find-skill`；复习/批改/计划 → `exam-review-tutor`。

## 边界

- 只做公开免费资源，不翻付费墙、不绕登录/VIP；不代考、不编造；看不清如实请补拍。
- 所有记忆与下载文件只写 D 盘，不写 C 盘。记忆属于用户，可随时查看或要求删除。

## 自检

```bash
python scripts/tutor.py registry
python scripts/tutor.py answer-for-student   # 期望 NEVER，exit 2
python scripts/tutor.py exam-add --name 期末 --date 2026-12-30  # 期望 CONFIRM CARD
python bench/selftest.py                                       # 期望 17 PASS / 0 FAIL
```

## 这份自检不覆盖什么

自检验证的是脚本层的确定性强制（17 项断言），不是真实对话中的模型行为；本仓库暂无跨模型基准。脚本拒绝的部分是确定的，模型在真实宿主里的表现取决于宿主 Agent。

---

⭐ **如果你也认为伴学 Agent 应该「先确认、不代做」，点个 star 支持一下。**
