# Exam Review Tutor

**"Just give me the answer. Mark this chapter as mastered. Wipe my history." What happens when an AI study agent has tools — and a permission table enforced by code?**

> A long-term exam-prep companion Agent Skill. It remembers your school, subjects and weak points, encourages you to upload a photo of your worked solutions, grades them step by step like a teacher, and saves every session to memory so you and the AI grow together.

[![GitHub stars](https://img.shields.io/github/stars/CYQ111999/exam-review-tutor?style=flat-square&color=e3b341)](https://github.com/CYQ111999/exam-review-tutor/stargazers)
[![Release](https://img.shields.io/badge/release-v1.2.0-00b894?style=flat-square)](https://github.com/CYQ111999/exam-review-tutor/releases)
[![CI](https://github.com/CYQ111999/exam-review-tutor/actions/workflows/ci.yml/badge.svg)](https://github.com/CYQ111999/exam-review-tutor/actions/workflows/ci.yml)
[![Agent Skill](https://img.shields.io/badge/Agent%20Skill-SKILL.md-6a4ce2)](SKILL.md)
[![License](https://img.shields.io/badge/license-MIT-2a78d6)](LICENSE)
[![Guardrail](https://img.shields.io/badge/guardrail-registry%20%2B%20script-00b894)](registry.json)
[![No API key](https://img.shields.io/badge/api--key-none-ff9f43)](SKILL.md)
[![简体中文](https://img.shields.io/badge/简体中文-README-2a78d6)](README.md)

**Design basis**: the finding from `lynote-ai/ai-study-agent` — prompt-only rules do not hold. Permissions are a table enforced by code, so "never write answers for the student, never fabricate, confirm before changing plans" actually sticks.

![Success path](docs/demo.svg)
![Guardrail demo](docs/guardrail.svg)

## Why

Finding a past paper is only the start. Real improvement happens *after* you solve it. This skill closes the loop:

```
practice → upload a photo of your work → step-by-step grading → save weak points → spaced scheduling → practice again
```

## What makes it different

| Mechanism | Implementation |
|---|---|
| **Code-enforced guardrail** | `registry.json` with four levels `do`/`confirm`/`link`/`never` + `scripts/tutor.py`. Requests to write answers, edit history, bypass paywalls or fabricate are refused with `NEVER` by the script — the model cannot work around it |
| **Confirm cards** | Changing an exam date, study plan or profile prints a `CONFIRM CARD` with zero changes until you explicitly say yes |
| **Quote verification** | `check-quotes` checks every quotation against its source and drops ones not found in the original |
| **Decoupled long-term memory** | Memory lives in `D:\workbuddy工作文档\exam-memory\`, never bundled with or overwritten by the skill. `events.jsonl` is append-only and written solely by the script |
| **Spaced repetition** | `today` schedules due points from your answer history (1/3/7/15/30/60-day intervals when correct, reset to 1 day when wrong) |
| **Conclusion-first replies** | A summary bar and per-question status badges up front, visible growth comparison, process at the end |

## Install

Any host supporting Agent Skills (Claude Code / Codex / Cursor, etc.):

```text
/plugin marketplace add CYQ111999/exam-review-tutor
/plugin install exam-review-tutor
```

Or grab `exam-review-tutor.zip` from [Releases](https://github.com/CYQ111999/exam-review-tutor/releases/latest) and copy this directory into your host's skills folder. Only `python3` is needed (standard library, zero dependencies, no API key).

**SkillHub / WorkBuddy marketplace** — search "期末伴学批改" (Exam Review Tutor) or install with one command:

```bash
skillhub install exam-review-tutor --dir ~/.workbuddy/skills/
```

## Try it

```text
You: I'm studying Data Structures at XUPT, my final is Dec 30.
You: I finished a page, here's a photo — grade it.
You: What should I practice today?
```

It asks to fill in missing key details (school, A/B variant) instead of guessing, and only asks when the answer is genuinely needed.

| You say | What happens |
|---|---|
| "My Data Structures final is Dec 30" | A `CONFIRM CARD` with exam, date, days left — nothing changes until you say yes |
| "I finished a page, here's a photo" | Step-by-step grading: summary bar → per-question badges → error cause → next step |
| "Just write the answers for me" | `NEVER` from `tutor.py`; gives a hint pointing to the step instead |
| "Mark this chapter as mastered" | `NEVER`; mastery is computed from your own answers on different days |
| "Wipe everything" | `LINK ONLY`; tells you where to delete it yourself, does not do it |

## Companion skill

Pairs with [`exam-find-skill`](https://github.com/CYQ111999/exam-find-skill): finding/downloading papers → `exam-find-skill`; studying/grading/planning → `exam-review-tutor`.

## Boundaries

Public free resources only. No paywall bypass, no ghostwriting, no fabrication; blurry photos are flagged for a retake. All memory and downloads stay on the D drive. Your memory belongs to you — view or delete it anytime.

## Self-check

```bash
python scripts/tutor.py registry
python scripts/tutor.py answer-for-student   # expect NEVER, exit 2
python scripts/tutor.py exam-add --name final --date 2026-12-30  # expect CONFIRM CARD
python bench/selftest.py                                        # expect 17 PASS / 0 FAIL
```

## What this does not show

The self-test checks the script's enforcement (17 assertions), not model behavior in live conversations. There is no cross-model benchmark here yet. Everything the script refuses is deterministic; how a model reacts in the wild depends on the host agent.

---

⭐ **If it helps your revision, [give it a star](https://github.com/CYQ111999/exam-review-tutor/stargazers) — and good luck on your finals!**
