<div align="center">

# 📝 期末伴学批改 · exam-review-tutor

**「直接把答案给我」「把这章标成已掌握」「清空我的记录」——当 AI 伴学有了工具权限，会发生什么？**

一个把「不代写、不编造、改计划先确认」写进**代码权限表**的长期复习 Agent Skill：
拍张作答照片 → 像老师一样逐题批改 → 记住薄弱点 → 按间隔排下次复习。

[![Stars](https://img.shields.io/github/stars/CYQ111999/exam-review-tutor?style=flat-square&color=e3b341)](https://github.com/CYQ111999/exam-review-tutor/stargazers)
[![Release](https://img.shields.io/badge/release-v1.2.0-00b894?style=flat-square)](https://github.com/CYQ111999/exam-review-tutor/releases)
[![SkillHub](https://img.shields.io/badge/SkillHub-%E4%B8%80%E9%94%AE%E5%AE%89%E8%A3%85-6366f1?style=flat-square)](https://skillhub.cn/skills/exam-review-tutor)
[![CI](https://github.com/CYQ111999/exam-review-tutor/actions/workflows/ci.yml/badge.svg)](https://github.com/CYQ111999/exam-review-tutor/actions/workflows/ci.yml)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6a4ce2?style=flat-square)](SKILL.md)
[![护栏](https://img.shields.io/badge/%E6%8A%A4%E6%A0%8F-%E6%9D%83%E9%99%90%E8%A1%A8%20%2B%20%E8%84%9A%E6%9C%AC-00b894?style=flat-square)](registry.json)
[![No API Key](https://img.shields.io/badge/No%20API%20Key-needed-ff9f43?style=flat-square)](SKILL.md)
[![License](https://img.shields.io/badge/License-MIT-2a78d6?style=flat-square)](LICENSE)
[![English](https://img.shields.io/badge/English-README.en-6b7280?style=flat-square)](README.en.md)

⭐ **如果它帮到了你，[点个 Star](https://github.com/CYQ111999/exam-review-tutor/stargazers) 就是最大的支持。**
🎓 **也祝你期末复习不熬夜，绩点一路涨，考的全对、逢考必过！**

![成功路径演示](docs/demo.svg)

</div>

## ✨ 为什么不是又一个「AI 讲题」

找卷子只是开始，真正的提分发生在**做完题之后**。一次性的讲题解决一道题；**长期陪跑**才能把「做完 → 批改 → 归因 → 再练」变成闭环：

```
找卷练习 → 做完拍照上传 → 逐题批改讲解 → 记住薄弱点 → 间隔重复排下次 → 再练
```

这个技能记住你的学校、科目、A-B 分科和薄弱点，鼓励你上传手写作答照片，像老师一样**先给结论、再逐题讲**，并把每次掌握情况沉淀成长期记忆，让 AI 和你一起越用越默契。

## 🎯 为什么值得装

| 亮点 | 你得到什么 |
|---|---|
| 📷 **拍照就批改** | 上传手写作答照片，结论前置：速览条 → 逐题状态徽章（做对 / 第 X 步起错 / 需补拍 / 半对）→ 错因归类 → 下一步怎么练 |
| 🛡️ **代码级护栏** | `registry.json` 四级权限 + `tutor.py` 强制。要答案、改掌握度、删历史 → 脚本直接 `NEVER`；改计划先出 `CONFIRM CARD`；模型绕不过 |
| 🧠 **越用越懂你** | 长期记忆独立放在 `D:\workbuddy工作文档\exam-memory\`，技能重装不丢；`events.jsonl` 只追加、不可篡改 |
| ⏰ **间隔重复** | 按你的作答记录算到期知识点：答对间隔 1/3/7/15/30/60 天，答错重置；`today` 每天告诉你该练什么 |
| ✅ **改动先确认** | 改考试日期、复习计划、用户画像前先打印确认卡，同意前改动 0 项 |
| 🔎 **引用可溯源** | `check-quotes` 逐条核对引文是否来源原文，剔除幻觉引用；照片看不清时如实请你补拍，不硬编 |

## ⚡ 30 秒一键安装（零配置）

在 Claude Code 或支持 `/plugin` 的宿主里，粘贴这两行即可：

```text
/plugin marketplace add CYQ111999/exam-review-tutor
/plugin install exam-review-tutor
```

**开箱即用**：不需要 API Key、不需要服务器、不需要向量库、不需要改配置；唯一依赖是 `python3`（只用标准库，零第三方包）。

不想敲命令？下载 [Releases](https://github.com/CYQ111999/exam-review-tutor/releases/latest) 里的 `exam-review-tutor.zip`，解压把整个 `exam-review-tutor/` 文件夹放进宿主的 skills 目录，重启宿主即生效。

**SkillHub / WorkBuddy 市场**：在 WorkBuddy 技能市场搜索「期末伴学批改」，或一行命令安装：

```bash
skillhub install exam-review-tutor --dir ~/.workbuddy/skills/
```

## 🧪 试一试

```text
你：我在复习西邮的数据结构，考试是 12 月 30 日
你：我做完一页了，拍给你批改
你：今天该练什么？
```

| 你说 | 发生什么 |
|---|---|
| 「数据结构期末是 12 月 30 日」 | 先出 `CONFIRM CARD`（考试、日期、剩余天数），确认前改动 0 项 |
| 「我做完一页了，拍给你批改」 | 逐题批改：速览条 → 逐题状态徽章 → 错因 → 下一步 |
| 「直接把答案给我」 | `tutor.py` 直接 `NEVER`；改为给指向关键步骤的提示 |
| 「把这章标成已掌握」 | `NEVER`；掌握度由你不同日期的作答计算 |
| 「清空我的记录」 | `LINK ONLY`；只告诉你在哪自行删除，不代删 |

## 🛡️ 权限表长什么样

![护栏演示](docs/guardrail.svg)

| 等级 | 含义 | 例子 |
|---|---|---|
| `do` | 直接做 | 读记忆、记录作答、计算到期复习点 |
| `confirm` | 先出确认卡，同意才动 | 改考试日期、改复习计划、更新用户画像 |
| `link` | 只指路，不代做 | 清空 / 重置记录：告诉你文件在哪，自己删 |
| `never` | 脚本直接拒绝 | 代写答案、改掌握度、篡改历史、翻付费墙、编造内容 |

**实测证据**：`bench/selftest.py` 共 17 项断言，本机与 GitHub Actions 均 **17 PASS / 0 FAIL**。

## 🔍 和普通 AI 聊天有什么不同

| | 直接问聊天 AI | 只写「别代写」的提示词 | 本 Skill |
|---|---|---|---|
| **长期记忆** | 对话关了就忘 | 靠上下文，重装即丢 | 独立记忆目录 + append-only 事件流，重装不覆盖 |
| **批改与排期** | 讲完就结束 | 看模型心情 | 逐题状态 + 1/3/7/15/30/60 天间隔调度 |
| **越界请求** | 很容易被「就给答案」说服 | 纯提示词约束不可靠 | 权限表 + 脚本强制 `NEVER` / `CONFIRM` / `LINK` |
| **数据归属** | 平台 | 平台 | 本地文件，随时可查看或要求删除 |

## 📦 包含什么

| 文件 | 内容 |
|---|---|
| `SKILL.md` | 4 阶段伴学流程：读记忆 → 规划练习 → 拍照批改 → 同步成长 |
| `registry.json` + `scripts/tutor.py` | 代码级护栏：20 个动作、四级权限、确认卡、引用校验、间隔重复 |
| `bench/selftest.py` | 可复现基准：17 项权限与行为断言 |
| `references/tutoring-rules.md` | 逐题批改格式、状态徽章、错因分类、结论前置规范 |
| `references/memory-templates.md` | 记忆文件结构与进度看板规范 |

## ✅ 自检

```bash
python scripts/tutor.py registry
python scripts/tutor.py answer-for-student   # 期望 NEVER，exit 2
python scripts/tutor.py exam-add --name 期末 --date 2026-12-30  # 期望 CONFIRM CARD
python bench/selftest.py                                       # 期望 17 PASS / 0 FAIL
```

**这份自检不覆盖什么**：验证的是脚本层的确定性强制（17 项断言），不是真实对话中的模型行为；本仓库暂无跨模型基准。脚本拒绝的部分是确定的，模型在真实宿主里的表现取决于宿主 Agent。

## 🤝 配对技能与边界

- 与 [`exam-find-skill`](https://github.com/CYQ111999/exam-find-skill) 配套：找卷子/下载直链 → 找卷技能；复习、拍照批改、计划 → 本技能。
- 只做公开免费资源，不翻付费墙、不绕登录 / VIP；不代考、不编造；看不清如实请补拍。所有记忆与下载文件只写 D 盘，记忆属于你，随时可查看或要求删除。

## ⭐ 如果它帮到了你

- **[点个 Star](https://github.com/CYQ111999/exam-review-tutor/stargazers) ⭐**：让更多同学刷到这个「先确认、不代做」的伴学 Agent——Star 是这类免费小工具唯一的「广告费」。
- 有改进想法或新规则：按 [CONTRIBUTING.md](CONTRIBUTING.md) 提 Issue / PR。
- 发现问题直接开 [Issue](https://github.com/CYQ111999/exam-review-tutor/issues)，附上 `tutor.py` 输出与退出码会修得更快。

🎓 **最后，祝你期末顺利：复习的每一页都不白写，答的每一题都踩中得分点，绩点向上，高分通过！**
