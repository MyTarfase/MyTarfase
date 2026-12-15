#!/usr/bin/env python3
"""同一份设置，换个写法还能读到吗？

Tarfase 的单文件教学实验，由 Codex 协助编写。需要 Python 3.11 或更高版本。
所有输入均为虚构示例。只处理下方内置字符串，不访问网络、用户配置或密钥。
只演示 TOML 结构，不能用来验证登录状态或远端服务。

运行本文件即可浏览对照表。加 --case nested 查看具体写法，加 --json 输出测试结果。
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass

if sys.version_info < (3, 11):
    sys.exit("此示例需要 Python 3.11 或更高版本。")
import tomllib


# 只用不含敏感信息的演示字段，值为虚构的团队代号。
BASE = '[mcp_servers.demo]\nurl = "https://example.invalid"\n'
FIELD = 'X-Demo-Team = "blue"'
HEAD = '[mcp_servers.demo.http_headers]\n'
EXPECTED = "blue"


@dataclass(frozen=True)
class Case:
    slug: str
    label: str
    sample: str
    lines: str
    tree: str


CASES = (
    Case("inline", "内联表", BASE + "http_headers = { " + FIELD + " }", "ok", "ok"),
    Case("nested", "嵌套表", BASE + HEAD + FIELD, "miss", "ok"),
    Case("dotted", "点号键", BASE + "http_headers." + FIELD, "ok", "ok"),
    Case("quoted", "带引号的表名", '[mcp_servers."demo".http_headers]\n' + FIELD,
         "miss", "ok"),
    Case("comment", "注释里的旧值", BASE + "# " + FIELD, "ok", "miss"),
    Case("sibling", "另一台服务器", BASE + "[mcp_servers.other.http_headers]\n" + FIELD,
         "miss", "miss"),
    Case("prefix", "名字相似的字段", BASE + 'http_headers = { Old-' + FIELD + ' }',
         "ok", "miss"),
    Case("type", "类型不对", BASE + 'http_headers = 1', "miss", "type"),
    Case("wrong", "值与预期不同", BASE + HEAD + 'X-Demo-Team = "green"',
         "miss", "different"),
    Case("duplicate", "重复定义", BASE + "http_headers = { " + FIELD + " }\n" + HEAD + FIELD,
         "ok", "syntax"),
)
LABELS = {"ok": "匹配", "miss": "未找到", "type": "类型错误",
          "different": "其他值", "syntax": "语法无效"}


def by_lines(sample: str) -> str:
    """刻意简化的反例。按表名截取几行，再在其中搜索字段文本。"""
    in_section = False
    for line in sample.splitlines():
        stripped = line.strip()
        if stripped.startswith("["):
            in_section = stripped == "[mcp_servers.demo]"
        elif in_section and re.search(r'X-Demo-Team\s*=\s*"blue"', stripped):
            return "ok"
    return "miss"


def by_tree(sample: str) -> str:
    """先读完整文档，再按路径逐级确认字段名和类型。"""
    try:
        current = tomllib.loads(sample)
    except tomllib.TOMLDecodeError:
        return "syntax"
    for key in ("mcp_servers", "demo", "http_headers", "X-Demo-Team"):
        if not isinstance(current, dict):
            return "type"
        if key not in current:
            return "miss"
        current = current[key]
    if not isinstance(current, str):
        return "type"
    return "ok" if current == EXPECTED else "different"


def evaluate(case: Case) -> dict:
    lines, tree = by_lines(case.sample), by_tree(case.sample)
    return {
        "case": case.slug, "label": case.label,
        "line_search": lines, "toml_parser": tree,
        "disagree": (lines == "ok") != (tree == "ok"),
        "expected": (lines, tree) == (case.lines, case.tree),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=[c.slug for c in CASES], help="展示一个示例的原文")
    parser.add_argument("--json", action="store_true", help="输出结构化测试结果")
    args = parser.parse_args()
    chosen = [c for c in CASES if args.case is None or c.slug == args.case]
    rows = [evaluate(c) for c in chosen]
    passed = sum(row["expected"] for row in rows)
    disagreements = sum(row["disagree"] for row in rows)
    if args.json:
        print(json.dumps({"checks": len(rows), "passed": passed,
                          "disagreements": disagreements, "rows": rows}, ensure_ascii=False))
    else:
        print("Tarfase · TOML 结构实验  /  全部为内置示例")
        print('目标是 demo 服务的 http_headers 中 X-Demo-Team 的值为 "blue"。')
        if args.case:
            print("\n" + chosen[0].sample + "\n")
        for r in rows:
            mark = "≠" if r["disagree"] else " "
            print(f"{mark} {r['case']:10} {r['label']}    "
                  f"逐行搜索 {LABELS[r['line_search']]}  /  "
                  f"TOML 解析 {LABELS[r['toml_parser']]}")
        print(f"\n符合预期 {passed}/{len(rows)}，对目标是否匹配的判断有 {disagreements} 处分歧。")
        print("≠ 表示只有一种方法判定匹配。测试通过表示结果符合预期，包括故意设置的反例。")
        print("先看 nested 为什么漏读，再看 comment 为什么误读。")
    return int(passed != len(rows))


if __name__ == "__main__":
    raise SystemExit(main())
