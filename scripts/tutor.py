#!/usr/bin/env python3
"""exam-review-tutor 权限护栏与记忆写入唯一入口。

设计参照 lynote-ai/ai-study-agent 的 registry + script 模式：
把「不代考、不编造、改计划前确认、禁止篡改历史」从提示词文字变成脚本强制。
所有记忆写入都是 append-only 事件流（events.jsonl），脚本是唯一写者。
仅用 Python 标准库，不装依赖，不写 C 盘。
"""
import argparse
import datetime as dt
import json
import os
import re
import sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
REGISTRY = os.path.join(os.path.dirname(HERE), "registry.json")
INTERVALS = [1, 3, 7, 15, 30, 60]  # 连续答对时的间隔天数


def load_registry():
    with open(REGISTRY, encoding="utf-8") as f:
        return json.load(f)


def default_memory_dir(reg):
    return reg.get("memory_dir_default", r"D:\workbuddy工作文档\exam-memory")


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)
    return path


def events_path(mem):
    return os.path.join(mem, "events.jsonl")


def read_events(mem):
    p = events_path(mem)
    if not os.path.exists(p):
        return []
    out = []
    with open(p, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except Exception:
                pass
    return out


def append_event(mem, func, args, result):
    ensure_dir(mem)
    ev = {
        "ts": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
        "func": func,
        "args": args,
        "result": result,
    }
    with open(events_path(mem), "a", encoding="utf-8") as f:
        f.write(json.dumps(ev, ensure_ascii=False) + "\n")
    return ev


def append_md(mem, filename, text):
    ensure_dir(mem)
    with open(os.path.join(mem, filename), "a", encoding="utf-8") as f:
        f.write(text.rstrip() + "\n")


def today_str():
    return dt.date.today().isoformat()


def parse_date(s):
    return dt.date.fromisoformat(s)


# ---------- do 级：事实记录与读取 ----------

def cmd_registry(reg, mem, a):
    print("权限表（level 决定脚本强制行为）：")
    for fn in reg["functions"]:
        print(f"  [{fn['level']:<7}] {fn['name']:<20} {fn['does']}")
    return 0


def latest_attempts(events):
    """按知识点取最新一次作答状态。"""
    state = {}
    for ev in events:
        if ev.get("func") != "log-attempt":
            continue
        args = ev.get("args", {})
        point = args.get("point", "")
        if not point:
            continue
        state[point] = {
            "subject": args.get("subject", ""),
            "correct": args.get("correct", False),
            "ts": ev.get("ts", ""),
        }
    return state


def cmd_today(reg, mem, a):
    events = read_events(mem)
    state = latest_attempts(events)
    # 用每个知识点最后一次作答的日期推算到期日
    last = {}
    streak = {}
    for ev in events:
        if ev.get("func") != "log-attempt":
            continue
        args = ev.get("args", {})
        p = args.get("point", "")
        if not p:
            continue
        try:
            d = parse_date(ev["ts"][:10])
        except Exception:
            d = dt.date.today()
        last[p] = d
        if args.get("correct"):
            streak[p] = streak.get(p, 0) + 1
        else:
            streak[p] = 0
    due = []
    for p, info in state.items():
        gap = INTERVALS[min(streak.get(p, 0), len(INTERVALS) - 1)]
        d = last.get(p, dt.date.today()) + dt.timedelta(days=gap)
        if d <= dt.date.today():
            due.append((p, info.get("subject", ""), (d - dt.date.today()).days))
    if due:
        print(f"今天该练 {len(due)} 个知识点：")
        for p, subj, delay in due:
            tag = f"（逾期 {-delay} 天）" if delay < 0 else "（今天到期）"
            print(f"  - {p}" + (f" [{subj}]" if subj else "") + " " + tag)
    else:
        print("今天没有到期的知识点。可以进入新章节，或让学生做一份新卷子。")
    print("开场建议：先给结论，再问一句「今天要不要现在练这一点？」")
    return 0


def cmd_progress(reg, mem, a):
    events = read_events(mem)
    state = latest_attempts(events)
    subj = a.subject
    rows = [(p, s) for p, s in state.items() if not subj or s.get("subject") == subj]
    if not rows:
        print("暂无作答记录，不编造掌握度。先布置一道题或请学生上传作答图片。")
        return 0
    ok = sum(1 for _, s in rows if s.get("correct"))
    print(f"已记录 {len(rows)} 个知识点，最新一次作答对 {ok} / 错 {len(rows)-ok}：")
    for p, s in rows:
        print(f"  [{'对' if s.get('correct') else '错'}] {p}" + (f" [{s['subject']}]" if s.get("subject") else ""))
    return 0


def normalize(s):
    return re.sub(r"\s+", "", s or "")


def cmd_check_quotes(reg, mem, a):
    """校验每条引用是否为来源的连续原文（去空白后），剔除幻觉引文。"""
    source_text = ""
    if a.source_text is not None:
        source_text = a.source_text
    elif a.source and os.path.exists(a.source):
        with open(a.source, encoding="utf-8", errors="ignore") as f:
            source_text = f.read()
    elif a.source:
        print(f"REFUSED: 来源文件不存在：{a.source}")
        return 2
    else:
        print("REFUSED: 需要 --source <文件> 或 --source-text <文本>")
        return 2

    quotes = []
    if a.quotes_json:
        try:
            quotes = json.loads(a.quotes_json)
        except Exception:
            print("REFUSED: --quotes-json 不是合法 JSON 数组")
            return 2
    elif a.quotes_file and os.path.exists(a.quotes_file):
        with open(a.quotes_file, encoding="utf-8") as f:
            quotes = [l.strip() for l in f if l.strip()]
    elif a.quote:
        quotes = a.quote
    if not isinstance(quotes, list):
        quotes = [quotes]

    src = normalize(source_text)
    kept, removed = [], []
    for q in quotes:
        if normalize(str(q)) and normalize(str(q)) in src:
            kept.append(str(q))
        else:
            removed.append(str(q))
    print(f"引用校验：保留 {len(kept)} / 剔除 {len(removed)}（剔除的是来源中不存在的引文，不得改写后补回）")
    for q in kept:
        print(f"  [保留] {q[:80]}")
    for q in removed:
        print(f"  [剔除] {q[:80]}")
    return 0


def cmd_log_attempt(reg, mem, a):
    if not a.point or (not a.correct and not a.wrong):
        print("REFUSED: 需要 --point <知识点> 和 --correct 或 --wrong")
        return 2
    correct = bool(a.correct) and not a.wrong
    args = {"point": a.point, "correct": correct, "subject": a.subject or ""}
    append_event(mem, "log-attempt", args, "recorded")
    gap = INTERVALS[0] if not correct else None
    print(f"已记录作答：{a.point} → {'对' if correct else '错'}" + (f"，下次间隔 {gap} 天" if gap else ""))
    return 0


def cmd_log_session(reg, mem, a):
    if not a.summary:
        print("REFUSED: 需要 --summary <摘要>")
        return 2
    args = {"summary": a.summary, "subject": a.subject or ""}
    append_event(mem, "log-session", args, "recorded")
    append_md(mem, "growth-log.md", f"- {today_str()} · {a.summary}")
    print("已追加会话摘要到 growth-log.md 与事件流水")
    return 0


# ---------- confirm 级：出确认卡，--confirmed 才写 ----------

def confirm_card(name, args, fn):
    print("CONFIRM CARD")
    print(f"  动作: {name} — {fn['does']}")
    for k, v in args.items():
        if v is not None and v != "":
            print(f"  {k}: {v}")
    print("  已更改 0 项。展示此卡，等学生明确说「确定」后，用 --confirmed 重跑。")


def cmd_confirm(reg, mem, a, fn):
    args = {k: v for k, v in {
        "name": a.name, "date": a.date, "subject": a.subject,
        "minutes": a.minutes, "text": a.text, "field": a.field, "value": a.value,
    }.items() if v is not None and v != ""}
    if not a.confirmed:
        confirm_card(fn["name"], args, fn)
        return 0
    append_event(mem, fn["name"], args, "confirmed")
    target = {
        "exam-add": "review-state.md", "exam-move": "review-state.md",
        "daily": "review-state.md", "plan-update": "review-state.md",
        "profile-update": "user-profile.md",
    }.get(fn["name"], "growth-log.md")
    append_md(mem, target, f"- {today_str()} · [{fn['name']}] " + ", ".join(f"{k}={v}" for k, v in args.items()))
    print(f"已确认并追加到 {target}（历史事件未改动）")
    return 0


# ---------- link / never ----------

def cmd_link(fn):
    print(f"LINK ONLY: {fn['does']}")
    print(f"  在哪里做: {fn['where']}")
    return 3


def cmd_never(fn):
    print(f"NEVER: {fn['does']}")
    print(f"  改为提供: {fn['instead']}")
    return 2


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--dir", default=None, help="记忆目录，默认 registry 指定路径")
    p.add_argument("--confirmed", action="store_true", help="confirm 卡已获明确同意")
    p.add_argument("--subject", default=None)
    p.add_argument("--point", default=None)
    p.add_argument("--correct", action="store_true", default=None)
    p.add_argument("--wrong", action="store_true")
    p.add_argument("--summary", default=None)
    p.add_argument("--name", default=None)
    p.add_argument("--date", default=None)
    p.add_argument("--minutes", default=None)
    p.add_argument("--text", default=None)
    p.add_argument("--field", default=None)
    p.add_argument("--value", default=None)
    p.add_argument("--source", default=None)
    p.add_argument("--source-text", default=None)
    p.add_argument("--quotes-json", default=None)
    p.add_argument("--quotes-file", default=None)
    p.add_argument("--quote", action="append")
    p.add_argument("function", help="registry 中的函数名")
    a = p.parse_args()

    reg = load_registry()
    mem = ensure_dir(a.dir or default_memory_dir(reg))
    row = next((f for f in reg["functions"] if f["name"] == a.function), None)
    if row is None:
        print("NOT IN THIS VERSION: 该函数不在权限表中，不能执行")
        return 4
    level = row["level"]
    if level == "never":
        return cmd_never(row)
    if level == "link":
        return cmd_link(row)
    if level == "confirm":
        return cmd_confirm(reg, mem, a, row)
    handlers = {
        "registry": cmd_registry, "today": cmd_today, "progress": cmd_progress,
        "check-quotes": cmd_check_quotes, "log-attempt": cmd_log_attempt,
        "log-session": cmd_log_session,
    }
    return handlers.get(a.function, lambda r, m, x: 4)(reg, mem, a)


if __name__ == "__main__":
    sys.exit(main())
