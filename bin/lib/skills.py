#!/usr/bin/env python3
"""Shared logic for bin/*.sh: read skills.yaml, validate, install, package."""

import argparse
import os
import re
import sys
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = ROOT / "skills"
SOURCES = ("own", "third-party")
TARGETS = ("claude-ai", "claude-code", "codex")
ABS_PATH = re.compile(r"~/\.(claude|codex|agents)\b|/Users/[a-z]|/home/[a-z]", re.IGNORECASE)
URL = re.compile(r"[a-z][a-z0-9+.-]*://\S+", re.IGNORECASE)  # 網址裡的 /users/ 不是本機路徑
TEXT_SUFFIXES = {".md", ".py", ".sh", ".js", ".mjs", ".cjs", ".ts", ".json", ".yaml", ".yml", ".txt", ".toml", ".html", ".css"}
IGNORED_NAMES = {".DS_Store", ".gitkeep", "__pycache__", "node_modules"}


def load_manifest():
    data = yaml.safe_load((ROOT / "skills.yaml").read_text(encoding="utf-8")) or {}
    settings = data.get("settings") or {}
    skills = data.get("skills") or {}
    return settings, skills


def skill_path(name, meta):
    return SKILLS_DIR / meta.get("source", "") / name


def find_skill_dirs():
    found = {}
    for source in SOURCES:
        base = SKILLS_DIR / source
        if not base.is_dir():
            continue
        for d in sorted(base.iterdir()):
            if d.is_dir() and d.name not in IGNORED_NAMES:
                found.setdefault(d.name, []).append(source)
    return found


def read_frontmatter(skill_md):
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not m:
        return None
    try:
        return yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        return None


def iter_files(path):
    for p in sorted(path.rglob("*")):
        if p.is_file() and not any(part in IGNORED_NAMES for part in p.relative_to(path).parts):
            yield p


# ---------------------------------------------------------------- catalog

CATALOG = "SKILLS.md"
TARGET_LABELS = {"claude-ai": "claude.ai", "claude-code": "Claude Code", "codex": "Codex"}


def _cell(text):
    return str(text or "").replace("|", "\\|").replace("\n", " ").strip()


def render_catalog(skills):
    """SKILLS.md is generated from skills.yaml only, so the same input always gives the same file."""
    def targets(meta):
        return "、".join(TARGET_LABELS.get(t, t) for t in (meta.get("targets") or []))

    def upstream(meta):
        url = meta.get("upstream") or ""
        short = re.sub(r"^https?://(www\.)?github\.com/", "", url).rstrip("/")
        return f"[{short}]({url})" if url else ""

    groups = {s: sorted((n, m or {}) for n, m in skills.items() if (m or {}).get("source") == s) for s in SOURCES}
    lines = [
        "# Skill 清單",
        "",
        "<!-- 這個檔案由 bin/catalog.sh 從 skills.yaml 產生，不要手動修改。 -->",
        "",
        f"倉庫目前管理 {len(skills)} 個 skill：自己寫的 {len(groups['own'])} 個，網路上抓的 {len(groups['third-party'])} 個。",
        "",
        "## 自己寫的（own）",
        "",
        "| Skill | 用途 | 安裝到 |",
        "|---|---|---|",
    ]
    for n, m in groups["own"]:
        lines.append(f"| [{n}](skills/own/{n}/SKILL.md) | {_cell(m.get('summary'))} | {targets(m)} |")
    lines += [
        "",
        "## 網路上抓的（third-party）",
        "",
        "| Skill | 用途 | 安裝到 | 來源 |",
        "|---|---|---|---|",
    ]
    for n, m in groups["third-party"]:
        lines.append(f"| [{n}](skills/third-party/{n}/SKILL.md) | {_cell(m.get('summary'))} | {targets(m)} | {upstream(m)} |")
    return "\n".join(lines) + "\n"


def catalog(check):
    _, skills = load_manifest()
    path = ROOT / CATALOG
    text = render_catalog(skills)
    current = path.read_text(encoding="utf-8") if path.is_file() else None
    if current == text:
        print(f"= {CATALOG} 已是最新")
        return 0
    if check:
        print(f"✗ {CATALOG} 沒有跟 skills.yaml 同步，請執行 bin/catalog.sh")
        return 1
    path.write_text(text, encoding="utf-8")
    print(f"✓ 已更新 {CATALOG}")
    return 0


# ---------------------------------------------------------------- validate

def validate():
    errors = []
    err = errors.append
    settings, skills = load_manifest()
    on_disk = find_skill_dirs()

    for name, sources in on_disk.items():
        if len(sources) > 1:
            err(f"{name}: own/ 和 third-party/ 都有同名的 skill")
        if name not in skills:
            err(f"{name}: 在 skills/{sources[0]}/ 裡，但 skills.yaml 沒有登記")

    for name, meta in skills.items():
        meta = meta or {}
        source = meta.get("source")
        if source not in SOURCES:
            err(f"{name}: source 要是 own 或 third-party（目前是 {source!r}）")
            continue
        targets = meta.get("targets") or []
        bad = [t for t in targets if t not in TARGETS]
        if not targets or bad:
            err(f"{name}: targets 要從 {', '.join(TARGETS)} 裡選（目前是 {targets!r}）")
        if not meta.get("summary"):
            err(f"{name}: 要寫 summary（一句話說明用途，會出現在 SKILLS.md）")
        if source == "third-party" and not meta.get("upstream"):
            err(f"{name}: third-party 的 skill 一定要寫 upstream")

        path = skill_path(name, meta)
        if not path.is_dir():
            other = [s for s in on_disk.get(name, []) if s != source]
            where = f"，但在 skills/{other[0]}/ 找到，跟 source 不一致" if other else ""
            err(f"{name}: 找不到 skills/{source}/{name}/{where}")
            continue

        skill_md = path / "SKILL.md"
        if not skill_md.is_file():
            err(f"{name}: 缺少 SKILL.md")
        else:
            fm = read_frontmatter(skill_md)
            if fm is None:
                err(f"{name}: SKILL.md 開頭沒有正確的 --- frontmatter ---")
            else:
                for key in ("name", "description"):
                    if not fm.get(key):
                        err(f"{name}: SKILL.md 缺少 {key}")
                if fm.get("name") and fm["name"] != name:
                    err(f"{name}: SKILL.md 的 name 是 {fm['name']!r}，要跟資料夾名稱一樣")

        allowed = set(meta.get("allow_abs_paths") or [])
        for rel in allowed:
            if not (path / rel).is_file():
                err(f"{name}: allow_abs_paths 裡的 {rel} 不存在")
        for f in iter_files(path):
            if f.suffix.lower() not in TEXT_SUFFIXES:
                continue
            if f.relative_to(path).as_posix() in allowed:
                continue
            try:
                lines = f.read_text(encoding="utf-8").splitlines()
            except UnicodeDecodeError:
                continue
            for i, line in enumerate(lines, 1):
                m = ABS_PATH.search(URL.sub("", line))
                if m:
                    err(f"{name}: {f.relative_to(ROOT)}:{i} 有絕對路徑 {m.group(0)!r}，請改成相對路徑")

    catalog_file = ROOT / CATALOG
    current = catalog_file.read_text(encoding="utf-8") if catalog_file.is_file() else None
    if current != render_catalog(skills):
        err(f"{CATALOG} 沒有跟 skills.yaml 同步，請執行 bin/catalog.sh 後一起 commit")

    if errors:
        for e in errors:
            print(f"✗ {e}")
        print(f"\n{len(errors)} 個問題")
        return 1
    print(f"✓ {len(skills)} 個 skill 檢查通過")
    return 0


# ---------------------------------------------------------------- install

def install(dry_run):
    settings, skills = load_manifest()
    dirs = {
        "claude-code": Path(os.path.expanduser(os.environ.get("CLAUDE_CODE_SKILLS_DIR") or settings.get("claude_code_dir", "~/.claude/skills"))),
        "codex": Path(os.path.expanduser(os.environ.get("CODEX_SKILLS_DIR") or settings.get("codex_dir", "~/.agents/skills"))),
    }
    wanted = {k: {} for k in dirs}
    for name, meta in skills.items():
        targets = (meta or {}).get("targets") or []
        for platform in dirs:
            if platform not in targets:
                continue
            if platform == "claude-code" and "claude-ai" in targets:
                print(f"- {name}: 有 claude-ai，Claude Code 靠同步，不建捷徑（規則 1）")
                continue
            wanted[platform][name] = skill_path(name, meta).resolve()

    def act(msg, fn):
        print(("[dry-run] " if dry_run else "") + msg)
        if not dry_run:
            fn()

    problems = 0
    for platform, base in dirs.items():
        # Remove links into this repo that are no longer wanted.
        if base.is_dir():
            for entry in sorted(base.iterdir()):
                if entry.is_symlink() and entry.name not in wanted[platform]:
                    target = Path(os.path.realpath(entry))
                    if ROOT in target.parents:
                        act(f"移除 {entry}（skills.yaml 已不需要）", entry.unlink)
        for name, src in wanted[platform].items():
            link = base / name
            if link.is_symlink():
                if Path(os.path.realpath(link)) == src:
                    print(f"= {link}")
                    continue
                act(f"更新 {link} → {src}", lambda l=link, s=src: (l.unlink(), l.symlink_to(s)))
            elif link.exists():
                print(f"! {link} 已經存在而且不是捷徑，略過。請先備份並移走它再執行。")
                problems += 1
            else:
                act(f"建立 {link} → {src}", lambda l=link, s=src: (l.parent.mkdir(parents=True, exist_ok=True), l.symlink_to(s)))
    return 1 if problems else 0


# ---------------------------------------------------------------- package

def package(names):
    settings, skills = load_manifest()
    if not names:
        names = [n for n, m in skills.items() if "claude-ai" in ((m or {}).get("targets") or [])]
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    for name in names:
        if name not in skills:
            print(f"✗ {name}: skills.yaml 沒有這個 skill")
            return 1
        path = skill_path(name, skills[name])
        out = dist / f"{name}.zip"
        out.unlink(missing_ok=True)
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in iter_files(path):
                zf.write(f, Path(name) / f.relative_to(path))
        with zipfile.ZipFile(out) as zf:
            tops = {n.split("/", 1)[0] for n in zf.namelist()}
        if tops != {name}:
            print(f"✗ {out.name}: 第一層應該只有 {name}/，實際是 {sorted(tops)}")
            return 1
        print(f"✓ {out.relative_to(ROOT)}")
    if not names:
        print("沒有 targets 含 claude-ai 的 skill，不用打包")
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate")
    p = sub.add_parser("install")
    p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("package")
    p.add_argument("names", nargs="*")
    p = sub.add_parser("catalog")
    p.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.cmd == "catalog":
        return catalog(args.check)
    if args.cmd == "validate":
        return validate()
    if args.cmd == "install":
        return install(args.dry_run)
    return package(args.names)


if __name__ == "__main__":
    sys.exit(main())
