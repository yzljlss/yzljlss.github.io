#!/usr/bin/env python3
"""从文章 Front Matter 同步标签/分类页面与 _data/taxonomy.yml 映射。

用法：python scripts/sync_taxonomy.py
新增/删除文章后运行一次即可；不会改动已有页面的手工内容。
"""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "_posts"
TAG_DIR = ROOT / "_tag_pages"
CATEGORY_DIR = ROOT / "_category_pages"
TAXONOMY_FILE = ROOT / "_data" / "taxonomy.yml"

BUILTIN_SLUGS = {
    "Jekyll": "jekyll",
    "GitHub Pages": "github-pages",
    "Mermaid": "mermaid",
    "KaTeX": "katex",
    "工具链": "toolchain",
    "随笔": "notes",
    "站点": "site",
}


def slugify(name: str) -> str:
    if name in BUILTIN_SLUGS:
        return BUILTIN_SLUGS[name]
    slug = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff]+", "-", name.strip().lower()).strip("-")
    return slug or "untitled"


def parse_front_matter(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    fm = text[4:end]
    result = {}
    for key in ("tags", "category", "categories"):
        match = re.search(rf"^{key}\s*:\s*(.*)$", fm, re.MULTILINE)
        if not match:
            continue
        value = match.group(1).strip()
        if value.startswith("[") and value.endswith("]"):
            items = [item.strip().strip("'\"") for item in value[1:-1].split(",") if item.strip()]
        elif value:
            items = [value.strip("'\"")]
        else:
            items = []
        if key == "tags":
            result["tags"] = items
        else:
            result.setdefault("categories", []).extend(items)
    return result


def load_mapping() -> dict:
    mapping = {"tags": {}, "categories": {}}
    if not TAXONOMY_FILE.exists():
        return mapping
    section = None
    for line in TAXONOMY_FILE.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped in ("tags:", "categories:"):
            section = stripped[:-1]
            continue
        if not line.startswith("  ") or ":" not in line or section is None:
            continue
        name, slug = stripped.split(":", 1)
        mapping[section][name.strip().strip("'\"")] = slug.strip().strip("'\"")
    return mapping


def save_mapping(mapping: dict) -> None:
    lines = ["tags:"]
    for name, slug in sorted(mapping["tags"].items()):
        lines.append(f"  {name}: {slug}")
    lines.append("categories:")
    for name, slug in sorted(mapping["categories"].items()):
        lines.append(f"  {name}: {slug}")
    TAXONOMY_FILE.write_text("\n".join(lines) + "\n", encoding="utf-8")


def ensure_page(directory: Path, slug: str, title: str, taxonomy_type: str) -> bool:
    directory.mkdir(parents=True, exist_ok=True)
    path = directory / f"{slug}.md"
    content = (
        "---\n"
        "layout: taxonomy\n"
        f"title: {title}\n"
        f"taxonomy_type: {taxonomy_type}\n"
        f"taxonomy_key: {title}\n"
        "---\n"
    )
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.write_text(content, encoding="utf-8")
    return True


def main() -> int:
    if not POSTS_DIR.exists():
        print("未找到 _posts 目录", file=sys.stderr)
        return 1

    tags, categories = set(), set()
    for path in sorted(POSTS_DIR.glob("*.md")):
        data = parse_front_matter(path)
        tags.update(data.get("tags", []))
        categories.update(data.get("categories", []))

    mapping = load_mapping()
    changed = False
    for group, names in (("tags", tags), ("categories", categories)):
        for name in sorted(names):
            if name not in mapping[group]:
                mapping[group][name] = slugify(name)
                changed = True

    if changed:
        save_mapping(mapping)
        print("已更新 _data/taxonomy.yml")
    else:
        print("_data/taxonomy.yml 无需更新")

    created = []
    for name, slug in mapping["tags"].items():
        if ensure_page(TAG_DIR, slug, name, "tag"):
            created.append(f"_tag_pages/{slug}.md")
    for name, slug in mapping["categories"].items():
        if ensure_page(CATEGORY_DIR, slug, name, "category"):
            created.append(f"_category_pages/{slug}.md")

    if created:
        print("新建页面:")
        for item in created:
            print(f"  + {item}")
    else:
        print("标签/分类页面已是最新")

    print(f"统计：{len(tags)} 个标签，{len(categories)} 个分类")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
