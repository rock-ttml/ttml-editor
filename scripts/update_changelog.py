#!/usr/bin/env python3
"""自动检测最新发行版之后、尚未发版的更新，生成 SVG/CSS 动画更新日志卡。

- GitHub Actions 里走 git：最新 tag 之后的提交（需 fetch-depth: 0 + fetch-tags）。
- 本地可用 --api 走 GitHub API：最新 Release 发布时间之后的提交。
- 过滤自动同步/合并/本脚本自己的提交；时间统一换算 Asia/Shanghai，含年月日时分。
- 生成 assets/changelog.svg，并把 README 里 <!-- changelog:start/end --> 之间
  的卡片引用更新为带内容哈希的地址（绕 GitHub 图片缓存）。内容没变则不改文件。
"""
import hashlib
import html
import json
import re
import subprocess
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SVG_PATH = ROOT / "assets" / "changelog.svg"
README_PATH = ROOT / "README.md"
REPO = "rock-ttml/ttml-editor"
CST = timezone(timedelta(hours=8))
MAX_ROWS = 12
SKIP = re.compile(r"^(同步歌词仓库|更新日志自动更新|Merge\b|merge\b)")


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
        ["git", "log", f"{tag}..HEAD", "--format=%aI%x1f%s"],
        cwd=ROOT, text=True,
    )
    rows = []
    for line in out.splitlines():
        if "\x1f" not in line:
            continue
        date, msg = line.split("\x1f", 1)
        rows.append((parse_dt(date), msg.strip()))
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
    rows = [
        (parse_dt(c["commit"]["author"]["date"]),
         c["commit"]["message"].split("\n")[0].strip())
        for c in commits
    ]
    return tag, parse_dt(published), rows


def esc(s):
    return html.escape(s, quote=True)


def build_svg(tag, tag_dt, rows):
    rows = [r for r in rows if r[1] and not SKIP.match(r[1])]
    rows.sort(key=lambda r: r[0], reverse=True)  # 最新在上
    total = len(rows)
    shown = rows[:MAX_ROWS]
    row_h = 48
    head_h = 104
    foot_h = 64 if total > MAX_ROWS else 44
    height = head_h + max(len(shown), 1) * row_h + foot_h
    w = 920
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{height}" '
        f'viewBox="0 0 {w} {height}" role="img" aria-label="更新日志">',
        "<style>text{font-family:MiSans,-apple-system,'PingFang SC',"
        "'Microsoft YaHei',sans-serif}</style>",
        f'<rect width="{w}" height="{height}" rx="32" fill="#ffffff"/>',
        f'<rect y="{height-10}" width="{w}" height="10" fill="#fa2c55"/>',
        '<circle cx="72" cy="52" r="8" fill="#fa2c55"/>',
        '<text x="100" y="66" font-size="38" font-weight="800" '
        'fill="#1d1d1f">更新日志</text>',
        f'<text x="{w-64}" y="66" font-size="20" fill="#86868b" '
        f'text-anchor="end">未发版 · {total} 项</text>',
    ]
    if not shown:
        parts.append(
            f'<text x="64" y="{head_h+32}" font-size="20" fill="#86868b">'
            "暂无未发版更新。</text>"
        )
    for i, (dt, msg) in enumerate(shown):
        y = head_h + i * row_h
        label = msg if len(msg) <= 34 else msg[:33] + "…"
        parts += [
            f'<text x="64" y="{y+30}" font-size="17" fill="#fa2c55" '
            f'font-family="ui-monospace,Menlo,monospace">{dt:%m-%d %H:%M}</text>',
            f'<text x="196" y="{y+31}" font-size="20" fill="#1d1d1f">'
            f"{esc(label)}</text>",
        ]
    if total > MAX_ROWS:
        parts.append(
            f'<text x="64" y="{height-34}" font-size="17" fill="#86868b">'
            f"还有 {total - MAX_ROWS} 项，见提交记录。</text>"
        )
    parts.append("</svg>")
    return chr(10).join(parts) + chr(10), total


def update_readme(svg_text, tag, total):
    digest = hashlib.sha256(svg_text.encode()).hexdigest()[:8]
    block = (
        "<!-- changelog:start -->\n"
        f'<p align="center"><img alt="更新日志：{esc(tag)} 之后未发版的更新" '
        f'src="assets/changelog.svg?v={digest}" width="920"></p>\n'
        "<!-- changelog:end -->"
    )
    text = README_PATH.read_text(encoding="utf-8")
    if "<!-- changelog:start -->" in text:
        new = re.sub(
            r"<!-- changelog:start -->.*?<!-- changelog:end -->",
            block, text, flags=re.S,
        )
    else:
        section = f"## 更新日志\n\n{block}\n\n"
        new = text.replace("## 联系", section + "## 联系", 1)
    if new != text:
        README_PATH.write_text(new, encoding="utf-8")
        return True
    return False


def main():
    tag, tag_dt, rows = from_api() if "--api" in sys.argv else from_git()
    svg, total = build_svg(tag, tag_dt, rows)
    changed = False
    if not SVG_PATH.exists() or SVG_PATH.read_text(encoding="utf-8") != svg:
        SVG_PATH.parent.mkdir(parents=True, exist_ok=True)
        SVG_PATH.write_text(svg, encoding="utf-8")
        changed = True
    changed = update_readme(svg, tag, total) or changed
    print(f"tag={tag} unreleased={total} changed={changed}")


if __name__ == "__main__":
    main()
