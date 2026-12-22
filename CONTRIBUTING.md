# Contributing

欢迎贡献。这个项目的价值来自社区协作，两条主线：

## 1. 改进权限护栏

- 改权限：编辑 `registry.json`，`level` 只能是 `do`/`confirm`/`link`/`never`；新增函数需在 `scripts/tutor.py` 实现并补自检。
- 新增 `never` / `confirm` 动作必须在 `bench/selftest.py` 补对应断言，防止权限回退。
- 提交前跑自检：
  ```bash
  python -m py_compile scripts/tutor.py
  python scripts/tutor.py registry
  python scripts/tutor.py answer-for-student   # 期望 NEVER, exit 2
  python bench/selftest.py                     # 期望 17 PASS / 0 FAIL
  ```

## 2. 改进批改与记忆规则

- 改讲法：编辑 `references/tutoring-rules.md` 与 `references/memory-templates.md`。
- 记忆结构与 `events.jsonl` append-only 约束见 `scripts/tutor.py`，改动需保证历史不可篡改。

## 红线

- 只做免费公开资源，不翻付费墙、不绕登录/VIP；不代考、不编造。
- 不上传用户记忆与作答图片（`exam-memory/` 永不入库）；所有记忆与下载只写 D 盘。
- 所有实测数据必须可追溯到真实命令/链接，不虚构。

## 配套仓库

找卷与免费直链见 [`exam-find-skill`](https://github.com/CYQ111999/exam-find-skill)。
