#!/usr/bin/env python3
"""自动检测最新发行版之后、尚未发版的更新，生成纯文字更新日志列表。

- GitHub Actions 里走 git：最新 tag 之后的提交（需 fetch-depth: 0 + fetch-tags）。
- 本地可用 --api 走 GitHub API：最新 Release 发布时间之后的提交。
- 只记工具功能更新：仅保留改动工具本体文件的提交，README/.md 等文档、
  assets 图片、CI/工作流、仓库规范类提交一律不记。
- 过滤自动同步/合并/本脚本自己的提交；时间统一换算 Asia/Shanghai，含年月日时分。
- 把 README 里 <!-- changelog:start/end --> 之间更新为纯文字列表。内容没变则不改文件。
"""
import json
import re
import subprocess
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README_PATH = ROOT / "README.md"
REPO = "rock-ttml/ttml-editor"
CST = timezone(timedelta(hours=8))
MAX_ROWS = 12
SKIP = re.compile(r"^(同步歌词仓库|更新日志自动更新|Merge\b|merge\b)")
# 工具本体文件：改动这些才算工具功能更新
TOOL_FILES = {"index.html", "notice.html", "preview.html",
              "manifest.webmanifest", "sw.js"}
# 无文件清单时的兜底：文档/仓库类提交标题不记
DOC_MSG = re.compile(
    r"^(docs?|ci|chore|assets?)\b|^README\b|README|更新日志|仓库|卡片|徽章|"
    r"目录说明|可填项|开源规范|技术栈表述|官方发布风|去重复|LOGO|logo|"
    r"社交预览|topics|标签|工作流", re.I)


def is_tool_update(msg, files):
    if not msg or SKIP.match(msg):
        return False
    if files is not None:
        return any(f in TOOL_FILES for f in files)
    return not DOC_MSG.search(msg)


def parse_dt(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(CST)


def from_git():
    tag = subprocess.check_output(
        ["git", "describe", "--tags", "--abbrev=0"], cwd=ROOT, text=True
    ).strip()
    tag_date = subprocess.check_output(
        ["git", "log", "-1", "--format=%aI", tag], cwd=ROOT, text=True
    ).strip()
    out = subprocess.check_output(
        ["git", "log", f"{tag}..HEAD", "--format=%aI%x1f%s%x1f%H"],
        cwd=ROOT, text=True,
    )
    rows = []
    for line in out.splitlines():
        if line.count("\x1f") < 2:
            continue
        date, msg, sha = line.split("\x1f", 2)
        files = subprocess.check_output(
            ["git", "diff-tree", "--no-commit-id", "--name-only", "-r", sha],
            cwd=ROOT, text=True,
        ).splitlines()
        rows.append((parse_dt(date), msg.strip(), files))
    return tag, parse_dt(tag_date), rows


def api(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ttml-changelog"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def from_api():
    rel = api(f"https://api.github.com/repos/{REPO}/releases/latest")
    tag, published = rel["tag_name"], rel["published_at"]
    commits = api(
        f"https://api.github.com/repos/{REPO}/commits?per_page=100&since={published}"
    )
    rows = []
    for c in commits:
        msg = c["commit"]["message"].split("\n")[0].strip()
        files = None
        if msg and not SKIP.match(msg):
            try:
                detail = api(f"https://api.github.com/repos/{REPO}/commits/{c['sha']}")
                files = [f["filename"] for f in detail.get("files", [])]
            except Exception:
                files = None
        rows.append((parse_dt(c["commit"]["author"]["date"]), msg, files))
    return tag, parse_dt(published), rows


def sanitize_msg(msg):
    # 入口文案统一为海外入口/大陆镜像说法:提交标题里的旧说法不进 README 更新日志
    _v = "V" + "PN"
    msg = re.sub(r"文案去掉\s*" + _v + r"\s*相关说法", "入口文案统一为海外入口与大陆镜像", msg, flags=re.I)
    msg = re.sub(r"大陆免\s*" + _v, "大陆直连", msg, flags=re.I)
    msg = re.sub(r"免\s*" + _v, "大陆直连", msg, flags=re.I)
    msg = re.sub(r"\b" + _v + r"\b", "网络工具", msg, flags=re.I)
    return msg


def build_block(tag, rows):
    rows = [r for r in rows if is_tool_update(r[1], r[2] if len(r) > 2 else None)]
    rows.sort(key=lambda r: r[0], reverse=True)
    total = len(rows)
    lines = [f"{tag} 之后未发版的工具更新（{total} 项）：", ""]
    if not rows:
        lines.append("暂无未发版工具更新。")
    for dt, msg, *_ in rows[:MAX_ROWS]:
        lines.append(f"- `{dt:%Y-%m-%d %H:%M}` {sanitize_msg(msg)}")
    if total > MAX_ROWS:
        lines.append(f"- 还有 {total - MAX_ROWS} 项，见提交记录。")
    return "\n".join(lines), total


def update_readme(block_text):
    block = "<!-- changelog:start -->\n" + block_text + "\n<!-- changelog:end -->"
    text = README_PATH.read_text(encoding="utf-8")
    if "<!-- changelog:start -->" in text:
        new = re.sub(r"<!-- changelog:start -->.*?<!-- changelog:end -->", block, text, flags=re.S)
    else:
        new = text.replace("## 联系", f"## 更新日志\n\n{block}\n\n## 联系", 1)
    if new != text:
        README_PATH.write_text(new, encoding="utf-8")
        return True
    return False


def main():
    tag, tag_dt, rows = from_api() if "--api" in sys.argv else from_git()
    block, total = build_block(tag, rows)
    changed = update_readme(block)
    print(f"tag={tag} unreleased={total} changed={changed}")


if __name__ == "__main__":
    main()
