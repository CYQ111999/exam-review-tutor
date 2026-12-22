# 更新日志

## 1.1.0

- 代码级护栏：`registry.json`（20 个动作，四级权限 `do`/`confirm`/`link`/`never`）+ `scripts/tutor.py`（纯标准库，只写 D 盘）。
- `never` 动作（如 `answer-for-student`、`write-assignment`、`set-mastery`、`edit-history`、`bypass-paywall`、`fabricate`）返回 exit 2；`link` 动作返回 exit 3；`confirm` 动作先打印 `CONFIRM CARD`，未加 `--confirmed` 前改动 0 项。
- `events.jsonl` append-only 且只由脚本写入；`check-quotes` 校验引用是否为来源连续原文；间隔重复按 1/3/7/15/30/60 天调度。
- 新增可复现基准 `bench/selftest.py`（17 项断言）与明暗自适应演示图（`docs/demo.svg`、`docs/guardrail.svg`）。
- 新增 CI 工作流、Issue/PR 模板、双语 README、插件市场元数据与 MIT 许可证；默认门面改为中文。
- 强化宣传门面：居中首屏、高信号徽章、30 秒一键安装、亮点对照表、权限表说明、Star 引导与考试祝福；`SKILL.md` / `CONTRIBUTING.md` / CI 等所有标题中文化；GitHub Release 提供 zip 直下。
- 长期记忆解耦在 `D:\workbuddy工作文档\exam-memory\`，永不随技能包打包。

## 1.0.0

- 初始长期期末复习伴学：记忆、规划、拍照批改、成长记录。
