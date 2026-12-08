#!/usr/bin/env python3
"""Report which pack mods the wiki has dealt with, and which it has not.

Usage:
    python3 tools/mod-coverage.py [--entries PATH] [--ignore PATH] [--strict]

Reads the pack's entry list (default: ../minecraft/work/client_entries.json,
falling back to ../minecraft/client/MODLIST.txt) and compares it with
wiki/mods.md and wiki/mods/*.md.

Buckets:

  article    a page in wiki/mods/ covers this mod: it is documented here
  triaged    named in mods.md or in an article body, so a decision exists
  ignored    listed in tools/coverage-ignore.txt as needing no mention
  missing    none of the above: the triage queue after a mod batch

It also lists pages in wiki/mods/ that match no mod in the pack, which is what
a removed mod looks like.

Exit status is 0 for a report, or 1 with --strict when anything is missing.
"""

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"


def server_repo() -> Path:
    """The game repo, whether this wiki is nested inside it or sitting next to it."""
    if (ROOT.parent / "tools" / "build_mrpack.py").exists():
        return ROOT.parent
    return ROOT.parent / "minecraft"


MC = server_repo()
DEFAULT_ENTRIES = MC / "work" / "client_entries.json"
FALLBACK_LIST = MC / "client" / "MODLIST.txt"
DEFAULT_IGNORE = ROOT / "tools" / "coverage-ignore.txt"

# Pack titles that do not match their article's H1. Add a line when a mod is
# renamed upstream or when an addon is covered inside its parent article.
ALIASES = {
    "gensokyo-delight-youkais-feasts": "youkais-feasts",
    "lets-do-wildernature": "wilder-nature",
    "touhou-little-maid-spell": "touhou-little-maid",
    "touhou-maid-affection": "touhou-little-maid",
    "touhoulittlemaid-self-talk": "touhou-little-maid",
    "touhou-little-maid-vanilla-companion": "touhou-little-maid",
}


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s.lower())


def load_entries(path: Path) -> list[dict]:
    if path.is_file():
        data = json.loads(path.read_text())
        return [
            {"title": e.get("title", ""), "slug": e.get("slug", "")}
            for e in data
            if e.get("kind") != "resourcepack"
        ]
    if FALLBACK_LIST.is_file():
        out = []
        for line in FALLBACK_LIST.read_text().splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = re.split(r"[\s,]+", line)
            out.append({"title": parts[0], "slug": parts[-1]})
        return out
    sys.exit(f"no pack entry list found at {path} or {FALLBACK_LIST}")


def load_ignore(path: Path) -> set[str]:
    if not path.is_file():
        return set()
    return {
        line.strip()
        for line in path.read_text().splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    }


def page_title(path: Path) -> str:
    for line in path.read_text().splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--entries", default=str(DEFAULT_ENTRIES))
    ap.add_argument("--ignore", default=str(DEFAULT_IGNORE))
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()

    entries = load_entries(Path(args.entries))
    ignored = load_ignore(Path(args.ignore))

    articles = {p: page_title(p) for p in sorted((WIKI / "mods").glob("*.md"))}
    article_stems = {p.stem for p in articles}
    article_norm = {norm(t): p.stem for p, t in articles.items()}
    corpus = norm(" ".join(p.read_text() for p in [WIKI / "mods.md", *articles]))

    have_article, triaged, skipped, missing = [], [], [], []
    for e in entries:
        title, slug = e["title"], e["slug"]
        target = ALIASES.get(slug)
        if slug in article_stems or (target and target in article_stems) or norm(title) in article_norm:
            have_article.append(e)
        elif (title and norm(title) in corpus) or (slug and norm(slug) in corpus):
            triaged.append(e)
        elif slug in ignored:
            skipped.append(e)
        else:
            missing.append(e)

    print(f"pack: {len(entries)} mods")
    print(f"  article   {len(have_article):3d}")
    print(f"  triaged   {len(triaged):3d}")
    print(f"  ignored   {len(skipped):3d}")
    print(f"  missing   {len(missing):3d}")

    if missing:
        print("\nNo mention anywhere (triage these):")
        for e in sorted(missing, key=lambda x: x["title"].lower()):
            print(f"  {e['title']}  [{e['slug']}]")

    pack_slugs = {e["slug"] for e in entries}
    aliased = set(ALIASES.values())
    stale = [
        (p, t)
        for p, t in articles.items()
        if p.stem not in pack_slugs and p.stem not in aliased and norm(t) not in {norm(e["title"]) for e in entries}
    ]
    if stale:
        print("\nPages with no matching mod in the pack:")
        for p, t in stale:
            print(f"  {p.relative_to(ROOT)}  ({t})")

    if args.strict and missing:
        sys.exit(1)


if __name__ == "__main__":
    main()
