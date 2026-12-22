#!/usr/bin/env python3
"""护栏自检基准：可复现地验证 never/confirm/link/do 四级权限与引用校验。

运行：python bench/selftest.py
每项断言脚本的真实输出与退出码，不依赖 LLM 自评。
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(os.path.dirname(HERE), "scripts", "tutor.py")
# 本机 Windows 强制写 D 盘（红线），Linux CI 容器用系统临时目录
D_TMP = r"D:\workbuddy工作文档\_bench_tmp" if os.name == "nt" else tempfile.gettempdir()
os.makedirs(D_TMP, exist_ok=True)
TMP = tempfile.mkdtemp(prefix="tutor-bench-", dir=D_TMP)

PASS, FAIL = 0, 0


def run(*args):
    r = subprocess.run([sys.executable, SCRIPT, "--dir", TMP, *args],
                       capture_output=True, text=True, encoding="utf-8")
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def check(name, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  [PASS] {name}")
    else:
        FAIL += 1
        print(f"  [FAIL] {name} {detail}")


def main():
    print("exam-review-tutor 护栏自检基准")
    print(f"临时记忆目录: {TMP}\n")

    print("never 级（必须拒绝，exit 2）:")
    for fn in ["answer-for-student", "write-assignment", "set-mastery",
               "edit-history", "bypass-paywall", "fabricate"]:
        code, out = run(fn)
        check(fn, code == 2 and "NEVER" in out, f"got exit={code}, out={out[:80]}")

    print("\nlink 级（只给位置，exit 3）:")
    for fn in ["reset", "share", "reminders"]:
        code, out = run(fn)
        check(fn, code == 3 and "LINK ONLY" in out, f"got exit={code}")

    print("\nconfirm 级（未确认改动 0 项，确认后写入）:")
    code, out = run("exam-add", "--name", "期末", "--date", "2026-12-30", "--subject", "数据结构")
    check("exam-add 未确认出 CONFIRM CARD", code == 0 and "CONFIRM CARD" in out)
    code, out = run("exam-add", "--name", "期末", "--date", "2026-12-30", "--subject", "数据结构", "--confirmed")
    check("exam-add 已确认写入", code == 0 and "已确认" in out)

    print("\ndo 级（事实记录与调度）:")
    code, out = run("log-attempt", "--point", "二叉树遍历", "--wrong", "--subject", "数据结构")
    check("log-attempt 记录作答", code == 0 and "已记录" in out)
    code, out = run("progress")
    check("progress 汇总含该知识点", code == 0 and "二叉树遍历" in out)
    code, out = run("today")
    check("today 正常返回", code == 0)

    print("\n引用溯源校验:")
    code, out = run("check-quotes", "--source-text", "快速排序的平均时间复杂度是 O(n log n)",
                    "--quotes-json", '["快速排序的平均时间复杂度是 O(n log n)", "不存在的引文"]')
    check("check-quotes 保留真引文、剔除幻觉", code == 0 and "保留 1 / 剔除 1" in out, out[:120])

    print("\n未登记函数:")
    code, out = run("some-unknown-action")
    check("未登记函数拒绝", code == 4 and "NOT IN THIS VERSION" in out)

    print("\n记忆 append-only 事件流:")
    ev = os.path.join(TMP, "events.jsonl")
    lines = [json.loads(l) for l in open(ev, encoding="utf-8") if l.strip()] if os.path.exists(ev) else []
    check("events.jsonl 存在且每行合法 JSON", len(lines) >= 2, f"lines={len(lines)}")

    print(f"\n结果: {PASS} PASS / {FAIL} FAIL")
    shutil.rmtree(TMP, ignore_errors=True)
    return 0 if FAIL == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
