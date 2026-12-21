#!/usr/bin/env python3
"""Build a static, browsable website from a directory of markdown wiki pages.

Usage:
    python3 build.py            # wiki/  -> site/
    python3 build.py --clean    # wipe site/ first

Content lives in wiki/ as plain markdown. Non-markdown files (images, pdfs,
data files) are copied through verbatim so they can be linked or embedded.

No network, no build daemon, no framework. Only python-markdown + pygments.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

import markdown
from markdown.extensions.toc import slugify as toc_slugify
from pygments.formatters import HtmlFormatter

ROOT = Path(__file__).resolve().parent
WIKI = ROOT / "wiki"
STATIC = ROOT / "static"
OUT = ROOT / "site"
VERSIONS_FILE = ROOT / "VERSIONS"
VERS = {"minecraft": "", "neoforge": "", "pack": ""}

SITE_TITLE = "Cirno's Frozen Corner"

# navigation grouping: folders are ordered and labelled deliberately. The home
# page is the brand link and is not repeated as a group.
GROUP_ORDER = ["start", "guides", "systems", "mods", "reference", "optional"]
GROUP_LABELS = {
    "start": "Start Here",
    "guides": "Guides",
    "systems": "Survival Mechanics",
    "mods": "Mods",
    "reference": "Reference",
    "optional": "Optional",
}

# Section cards injected into the landing page at the <!-- landing-sections -->
# marker. Keys must exist; a missing one is skipped rather than rendered broken.
LANDING_SECTIONS = [
    {
        "label": "Start Here",
        "blurb": "Install the pack, then get through your first days.",
        "links": [
            "start/client-setup",
            "start/first-day",
            "start/six-habits",
            "start/survival-recipes",
        ],
    },
    {
        "label": "Guides",
        "blurb": "Practical plans for a base, food, water, fishing, fighting and automation.",
        "links": [
            "guides/index",
            "guides/farming",
            "guides/cooking",
            "guides/warm-base",
            "guides/fishing",
            "guides/expeditions",
        ],
    },
    {
        "label": "Survival Mechanics",
        "blurb": "The rules of this world, one mechanic per page.",
        "links": [
            "systems/index",
            "systems/cold",
            "systems/heat",
            "systems/thirst",
            "systems/food",
            "systems/combat",
            "systems/boss-respawn",
            "systems/raid-bosses",
            "systems/travel",
            "systems/map",
        ],
    },
    {
        "label": "Mods",
        "blurb": "What each content mod adds and how to use it.",
        "links": [
            "mods",
            "mods/everlasting-winter",
            "mods/youkais-feasts",
            "mods/aquaculture",
            "mods/mowzies-mobs",
            "mods/touhou-little-maid",
        ],
    },
    {
        "label": "Reference",
        "blurb": "Rules, inventories, custom items, commands and the changelog.",
        "links": [
            "reference/settings",
            "reference/custom-layer",
            "reference/mod-inventory",
            "reference/items",
            "reference/commands",
            "reference/changelog",
        ],
    },
    {
        "label": "Optional",
        "blurb": "Client preferences and the one optional mod.",
        "links": ["optional/looks", "optional/voice"],
    },
]

# Pages offered in the sidebar's pinned pane, by key. The label is the page title,
# so a pin never drifts from the page it points at.
PINNED_PAGES = [
    "reference/changelog",
]

# Sidebar labels that differ from the page H1, by page key.
NAV_LABELS = {
    "guides/index": "Overview",
    "systems/index": "Overview",
}

# Curated sidebar order inside a group, by page key (path without .md).
# Unlisted pages follow, sorted by title, so a new page never disappears.
NAV_ORDER = {
    "start/client-setup": 1,
    "start/first-day": 2,
    "start/six-habits": 3,
    "start/survival-recipes": 4,
    "guides/farming": 1,
    "guides/cooking": 2,
    "guides/water": 3,
    "guides/warm-base": 4,
    "guides/fishing": 5,
    "guides/flower-room": 6,
    "guides/combat": 7,
    "guides/maid-upgrades": 8,
    "guides/expeditions": 9,
    "guides/vanilla-automation": 10,
    "guides/automation-additions": 11,
    "guides/exposure-pictures": 12,
    "systems/cold": 1,
    "systems/heat": 2,
    "systems/thirst": 3,
    "systems/food": 4,
    "systems/stamina": 5,
    "systems/combat": 6,
    "systems/maid-combat": 7,
    "systems/boss-respawn": 8,
    "systems/raid-bosses": 9,
    "systems/death": 10,
    "systems/experience": 11,
    "systems/hazards": 12,
    "systems/inventory": 13,
    "systems/storage": 14,
    "systems/travel": 15,
    "systems/map": 16,
    "systems/world": 17,
    "mods/everlasting-winter": 1,
    "mods/snowy-spirit": 2,
    "mods/winter-overhaul": 3,
    "mods/festive-delight": 4,
    "mods/youkais-feasts": 5,
    "mods/aquaculture": 6,
    "mods/mowzies-mobs": 7,
    "mods/lootr": 8,
    "mods/bountiful": 9,
    "mods/touhou-little-maid": 10,
    "mods/touhou-little-maid-spell": 11,
    "mods/fumo": 12,
    "mods/wilder-nature": 13,
    "mods/wildex": 14,
    "mods/comforts": 15,
    "mods/immersive-melodies": 16,
    "mods/phonon": 17,
    "reference/settings": 1,
    "reference/custom-layer": 2,
    "reference/mod-inventory": 3,
    "reference/fair-play": 4,
    "reference/commands": 5,
    "reference/finding-things-out": 6,
    "reference/items": 7,
    "reference/changelog": 8,
    "optional/looks": 1,
    "optional/voice": 2,
}

MD_EXTENSIONS = [
    "extra",
    "sane_lists",
    "toc",
    "codehilite",
    "admonition",
]
MD_CONFIG = {
    "toc": {"permalink": "#", "permalink_class": "hlink", "toc_depth": "2-3"},
    "codehilite": {"css_class": "codehilite", "guess_lang": False, "linenums": False},
}

WIKILINK_RE = re.compile(r"\[\[([^\[\]|#]+)(?:#([^\[\]|]+))?(?:\|([^\[\]]+))?\]\]")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
FENCE_RE = re.compile(r"^\s*(```+|~~~+)\s*([\w+-]*)")


# --------------------------------------------------------------------------
# link resolution
# --------------------------------------------------------------------------


@dataclass
class Page:
    """One markdown file, plus everything derived from it."""

    source: Path
    rel: str  # e.g. "game/items.md"
    key: str  # e.g. "game/items"  (link target, no extension)
    url: str  # e.g. "game/items.html"  (site-root relative)
    title: str = ""
    raw: str = ""
    body: str = ""
    toc: str = ""
    outbound: set[str] = field(default_factory=set)
    backlinks: set[str] = field(default_factory=set)
    needs_mermaid: bool = False
    description: str = ""


class Resolver:
    """Resolves [[wikilink]] targets to pages, tolerating loose names."""

    def __init__(self, pages: list[Page]) -> None:
        self.by_key: dict[str, Page] = {}
        self.by_name: dict[str, list[Page]] = {}
        self.by_title: dict[str, Page] = {}
        for p in pages:
            self.by_key[p.key.lower()] = p
            stem = Path(p.key).name.lower()
            self.by_name.setdefault(stem, []).append(p)
            if p.title:
                self.by_title.setdefault(p.title.lower(), p)

    def resolve(self, target: str) -> Page | None:
        t = target.strip().lower().replace("\\", "/")
        t = re.sub(r"\.md$", "", t)
        if t.startswith("./"):
            t = t[2:]
        if t in self.by_key:
            return self.by_key[t]
        hits = self.by_name.get(t.split("/")[-1])
        if hits and len(hits) == 1:
            return hits[0]
        if t in self.by_title:
            return self.by_title[t]
        return None


# --------------------------------------------------------------------------
# markdown preprocessing
# --------------------------------------------------------------------------


def _split_inline_code(line: str) -> list[tuple[str, bool]]:
    """Split a line into (chunk, is_inline_code) pieces.

    Wikilinks inside `backticks` must stay literal: they are documentation about
    the syntax, not links. This walks backtick runs of equal length.
    """
    parts: list[tuple[str, bool]] = []
    buf: list[str] = []
    ticks: int | None = None
    i, n = 0, len(line)
    while i < n:
        if line[i] == "`":
            j = i
            while j < n and line[j] == "`":
                j += 1
            run = j - i
            chunk = line[i:j]
            if ticks is None:
                if buf:
                    parts.append(("".join(buf), False))
                buf = []
                ticks = run
                buf.append(chunk)
            elif run == ticks:
                buf.append(chunk)
                parts.append(("".join(buf), True))
                buf = []
                ticks = None
            else:
                buf.append(chunk)
            i = j
        else:
            buf.append(line[i])
            i += 1
    if buf:
        parts.append(("".join(buf), ticks is not None))
    return parts


def _strip_fences_aware(text: str) -> list[tuple[str, bool]]:
    """Return (line, inside_code_fence) pairs."""
    out: list[tuple[str, bool]] = []
    fence: str | None = None
    for line in text.split("\n"):
        m = FENCE_RE.match(line)
        if fence is None and m:
            fence = m.group(1)
            out.append((line, True))
            continue
        if fence is not None:
            if line.strip().startswith(fence):
                fence = None
            out.append((line, True))
            continue
        out.append((line, False))
    return out


MULTILINE_WIKILINK_RE = re.compile(r"\[\[[^\[\]]*?\[\[", re.S)


def _join_wrapped_wikilinks(text: str) -> str:
    """Collapse newlines inside [[...]] so a link wrapped across lines still resolves.

    Without this a wrapped wikilink is not a link at all: it renders as literal
    brackets and is never reported as broken, which makes it invisible to the build.
    """
    def repl(m: re.Match[str]) -> str:
        return re.sub(r"\s*\n\s*", " ", m.group(0))

    return re.sub(r"\[\[[^\[\]]*?\]\]", repl, text, flags=re.S)


def expand_wikilinks(page: Page, text: str, resolver: Resolver) -> str:
    """Rewrite [[target]] / [[target|label]] / [[target#heading]] into page-relative links."""
    text = _join_wrapped_wikilinks(text)
    depth = page.rel.count("/")
    up = "../" * depth
    needs_mermaid = False
    lines: list[str] = []

    for line, in_code in _strip_fences_aware(text):
        if in_code:
            lines.append(line)
            continue

        def repl(m: re.Match[str]) -> str:
            target, anchor, label = m.group(1), m.group(2), m.group(3)
            shown = label or (target.strip() + (f" › {anchor}" if anchor else ""))
            hit = resolver.resolve(target)
            if hit is None:
                return f'<span class="wl-broken" title="no page matches this link">{html.escape(shown)}</span>'
            page.outbound.add(hit.key)
            href = up + hit.url
            if anchor:
                href += "#" + toc_slugify(anchor, "-")
            return f"[{shown}]({href})"

        lines.append(
            "".join(
                chunk if is_code else WIKILINK_RE.sub(repl, chunk)
                for chunk, is_code in _split_inline_code(line)
            )
        )

    text = "\n".join(lines)

    # ```mermaid blocks become live diagrams rather than highlighted code
    def mermaid_repl(m: re.Match[str]) -> str:
        nonlocal needs_mermaid
        needs_mermaid = True
        body = html.escape(m.group(1).strip())
        return f'<div class="mermaid">{body}</div>'

    text = re.sub(
        r"^\s*```+mermaid\s*\n(.*?)^\s*```+\s*$",
        mermaid_repl,
        text,
        flags=re.S | re.M,
    )
    if needs_mermaid:
        page.needs_mermaid = True
    return text


def first_heading(text: str) -> str | None:
    for line, in_code in _strip_fences_aware(text):
        if in_code:
            continue
        m = HEADING_RE.match(line)
        if m and len(m.group(1)) == 1:
            return m.group(2).strip()
    return None


def plain_text(text: str) -> str:
    """Rough markdown -> text, for the search index and meta descriptions."""
    text = re.sub(r"^\s*```.*?^\s*```\s*$", " ", text, flags=re.S | re.M)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[\[([^\[\]|]+)(?:\|([^\[\]]+))?\]\]", lambda m: m.group(2) or m.group(1), text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[#>*_`~|]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


# --------------------------------------------------------------------------
# assets
# --------------------------------------------------------------------------





# --------------------------------------------------------------------------
# rendering
# --------------------------------------------------------------------------


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def nav_html(pages: list[Page], current: Page | None) -> str:
    """Collapsible sidebar groups. Pages nested deeper than one folder are
    reached from their parent page instead of crowding the sidebar."""
    groups: dict[str, list[Page]] = {}
    for p in pages:
        if p.key == "index" or p.key.count("/") > 1:
            continue
        # mods.md is the index for the mods/ folder, so it leads that group
        top = "mods" if p.key == "mods" else (p.key.split("/")[0] if "/" in p.key else "")
        if not top:
            continue
        groups.setdefault(top, []).append(p)

    def order(top: str) -> tuple[int, str]:
        if top in GROUP_ORDER:
            return (GROUP_ORDER.index(top), "")
        return (len(GROUP_ORDER), top.lower())

    current_top = ""
    if current is not None:
        current_top = "mods" if current.key == "mods" else (
            current.key.split("/")[0] if "/" in current.key else ""
        )

    parts: list[str] = []
    for top in sorted(groups, key=order):
        # an index page leads its group; flat pages follow nested ones
        items = sorted(
            groups[top],
            key=lambda p: (
                not (p.key.endswith("index") or p.key == "mods"),
                p.key.count("/") > 1,
                NAV_ORDER.get(p.key, 10_000),
                p.title.lower(),
            ),
        )
        label = GROUP_LABELS.get(top, top.replace("-", " ").title())
        is_current = current is not None and top == current_top
        open_attr = " open" if is_current else ""
        current_attr = ' data-current="true"' if is_current else ""
        parts.append(
            f'<details class="nav-group" data-group="{esc(top)}"{current_attr}{open_attr}>'
        )
        parts.append(f'<summary class="gtitle">{esc(label)}</summary>')
        for p in items:
            cls = "current" if current is not None and p.key == current.key else ""
            shown = NAV_LABELS.get(p.key, p.title)
            parts.append(
                f'<a class="{cls}" href="{current_rel(current)}{p.url}">{esc(shown)}</a>'
            )
        parts.append("</details>")
    return "\n".join(parts)


def landing_sections_html(pages: list[Page]) -> str:
    """The landing page's section cards, built from LANDING_SECTIONS."""
    by_key = {p.key: p for p in pages}
    cards: list[str] = []
    for section in LANDING_SECTIONS:
        links = [
            f'<a class="s-link" href="{esc(by_key[key].url)}">{esc(NAV_LABELS.get(key, by_key[key].title))}</a>'
            for key in section["links"]
            if key in by_key
        ]
        if not links:
            continue
        cards.append(
            '<div class="section-card">'
            f'<div class="s-title">{esc(section["label"])}</div>'
            f'<p class="s-desc">{esc(section["blurb"])}</p>'
            f'<div class="s-links">{"".join(links)}</div>'
            "</div>"
        )
    return '<div class="section-grid">' + "".join(cards) + "</div>"


def current_rel(page: Page | None) -> str:
    if page is None:
        return ""
    return "../" * page.rel.count("/")


PAGE_TMPL = """<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · {site}</title>
<meta name="description" content="{desc}">
<link rel="stylesheet" href="{base}assets/wiki.css">
<link rel="stylesheet" href="{base}assets/pygments.css">
</head>
<body data-base="{base}">
<div class="shell">
  <aside class="sidebar">
    <div class="brand"><a href="{base}index.html">{site}</a>{brand_tag}</div>
    <div class="searchbox">
      <input id="q" type="search" placeholder="Search page titles and text   /" autocomplete="off" spellcheck="false">
      <div class="results" id="results"></div>
    </div>
    <div class="nav-scroll">
      <nav class="nav">{nav}</nav>
    </div>
    <div class="sidebar-bottom">
      {pins}
      <div class="nav-footer">
        <button onclick="toggleTheme()">Theme</button>
        <a class="chip" href="{base}graph.html">Graph</a>
        <a class="chip" href="{base}all.html">All pages</a>
      </div>
    </div>
  </aside>
  <main class="main">
    <article class="content">
      <div class="crumbs">{crumbs}</div>
      <h1>{title}</h1>
      {body}
      {backlinks}
      <div class="page-meta">
        <span class="chip">{source}</span>
        <span class="chip">{words} words</span>
        {version_chip}
        <a class="chip" href="{base}graph.html">neighbourhood</a>
      </div>
    </article>
    {toc_rail}
  </main>
</div>
<button id="menu-btn" onclick="toggleMenu()" aria-label="Navigation">☰</button>
<script src="{base}assets/wiki.js"></script>
{mermaid}
</body>
</html>
"""

MERMAID = """<script type="module">
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
mermaid.initialize({startOnLoad:true,theme:document.documentElement.dataset.theme==='dark'?'dark':'default'});
</script>"""


def version_chip() -> str:
    """The engine version, static across a release line, shown in the footer chips."""
    mc = VERS["minecraft"]
    return f'<span class="chip">Minecraft {esc(mc)}</span>' if mc else ""


def brand_tag() -> str:
    """The pinned server version, in the sidebar next to the site name on every page.

    The game version rarely moves, so it is not the number a player needs at a glance. The
    release the server is running is.
    """
    pack = VERS["pack"]
    if not pack:
        return '<span class="tag">wiki</span>'
    mc, nf = VERS["minecraft"], VERS["neoforge"]
    title = f"Server version {pack}"
    if mc:
        title += f", Minecraft {mc}" + (f" / NeoForge {nf}" if nf else "")
    return f'<span class="tag" title="{esc(title)}">{esc(pack)}</span>'


def pinned_html(pages: list[Page], current: Page | None) -> str:
    """The persistent pane at the bottom of the sidebar."""
    by_key = {p.key: p for p in pages}
    links: list[str] = []
    for key in PINNED_PAGES:
        pin = by_key.get(key)
        if pin is None:
            continue
        cls = "current" if current is not None and pin.key == current.key else ""
        links.append(
            f'<a class="{cls}" href="{current_rel(current)}{pin.url}">{esc(pin.title)}</a>'
        )
    if not links:
        return ""
    return '<div class="pinned"><div class="gtitle">Pinned</div>' + "".join(links) + "</div>"


def read_versions() -> dict[str, str]:
    """Parse the key = value VERSIONS file. Unknown keys are ignored."""
    out = {"minecraft": "", "neoforge": "", "pack": ""}
    if not VERSIONS_FILE.exists():
        return out
    for line in VERSIONS_FILE.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if "=" not in line:
            continue
        k, v = (part.strip() for part in line.split("=", 1))
        if k in out:
            out[k] = v
    return out


def server_repo() -> Path:
    """The game repo, whether this wiki is nested inside it or sitting next to it."""
    if (ROOT.parent / "tools" / "build_mrpack.py").exists():
        return ROOT.parent
    return ROOT.parent / "minecraft"


def production_version() -> dict[str, str]:
    """Best-effort read of the live version from the server repo's production branch.

    The wiki documents what players are running, which is the production branch, not whichever
    branch of the server repo happens to be checked out. Silent when the repo is not nearby.
    """
    mc = server_repo()
    if not (mc / ".git").exists():
        return {}
    src = ""
    for ref in ("prod", "main"):
        try:
            out = subprocess.run(
                ["git", "-C", str(mc), "show", f"{ref}:tools/build_mrpack.py"],
                capture_output=True,
                text=True,
                timeout=10,
            )
        except (OSError, subprocess.SubprocessError):
            return {}
        if out.returncode == 0:
            src = out.stdout
            break
    if not src:
        return {}
    found = {}
    m = re.search(r'^VERSION\s*=\s*"([^"]+)"', src, re.M)
    if m:
        found["pack"] = m.group(1)
    m = re.search(r'"minecraft"\s*:\s*"([^"]+)"', src)
    if m:
        found["minecraft"] = m.group(1)
    m = re.search(r'"neoforge"\s*:\s*"([^"]+)"', src)
    if m:
        found["neoforge"] = m.group(1)
    return found


def render_page(page: Page, pages: list[Page]) -> str:
    base = current_rel(page)
    up = base

    crumbs_parts = []
    segs = page.key.split("/")
    pages_by_key = {p.key: p for p in pages}
    for i in range(len(segs) - 1):
        seg = segs[i]
        if i == 0:
            label = GROUP_LABELS.get(seg, seg.replace("-", " "))
        elif "/".join(segs[: i + 1]) in pages_by_key:
            label = pages_by_key["/".join(segs[: i + 1])].title
        else:
            label = seg.replace("-", " ")
        crumbs_parts.append(esc(label))
    crumb = " / ".join(crumbs_parts) or '<a href="' + base + 'index.html">home</a>'

    bl = ""
    if page.backlinks:
        items = "".join(
            f'<li><a href="{up}{p.url}">{esc(p.title)}</a></li>'
            for p in sorted(
                (x for x in pages if x.key in page.backlinks), key=lambda x: x.title.lower()
            )
        )
        bl = f'<div class="backlinks"><h2>Linked from</h2><ul>{items}</ul></div>'

    toc_rail = ""
    if page.toc and page.toc.count("<li>") >= 2:
        toc_rail = (
            '<nav class="toc-rail"><div class="toc-title">On this page</div>'
            + page.toc
            + "</nav>"
        )

    words = len(page.raw.split())
    return PAGE_TMPL.format(
        title=esc(page.title),
        site=esc(SITE_TITLE),
        desc=esc(page.description or plain_text(page.raw)[:150]),
        base=base,
        nav=nav_html(pages, page),
        pins=pinned_html(pages, page),
        crumbs=crumb,
        body=page.body,
        backlinks=bl,
        source=esc(page.rel),
        words=words,
        version_chip=version_chip(),
        brand_tag=brand_tag(),
        toc_rail=toc_rail,
        mermaid=MERMAID if page.needs_mermaid else "",
    )


def render_all_page(pages: list[Page]) -> str:
    cards = "".join(
        f'<a class="card" href="{p.url}"><div class="c-title">{esc(p.title)}</div>'
        f'<div class="c-desc">{esc(p.key)}</div></a>'
        for p in sorted(pages, key=lambda x: x.key.lower())
    )
    body = f'<p>{len(pages)} pages. Sorted by path.</p><div class="grid-cards">{cards}</div>'
    return (
        PAGE_TMPL.format(
            title="All pages",
            site=esc(SITE_TITLE),
            desc="Index of every page",
            base="",
            nav=nav_html(pages, None),
            pins=pinned_html(pages, None),
            crumbs="",
            body=body,
            backlinks="",
            source="generated",
            words=0,
            version_chip=version_chip(),
            brand_tag=brand_tag(),
            toc_rail="",
            mermaid="",
        )
    )


def render_graph_page(pages: list[Page]) -> str:
    body = (
        '<p>Every page is a node; every link is an edge. Bigger nodes have more inbound '
        'links. Drag a node to pin it, click it to open the page, scroll to zoom.</p>'
        '<div id="graph-wrap"><canvas id="graph"></canvas>'
        '<div class="graph-hint">scroll to zoom · drag to pan · double-click to reset</div></div>'
        f'<script src="assets/graph.js"></script>'
    )
    return PAGE_TMPL.format(
        title="Link graph",
        site=esc(SITE_TITLE),
        desc="Link graph of the whole wiki",
        base="",
        nav=nav_html(pages, None),
        pins=pinned_html(pages, None),
        crumbs="",
        body=body,
        backlinks="",
        source="generated",
        words=0,
        version_chip=version_chip(),
        brand_tag=brand_tag(),
        toc_rail="",
        mermaid="",
    )


# --------------------------------------------------------------------------
# main
# --------------------------------------------------------------------------


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--clean", action="store_true", help="remove the output directory first")
    ap.add_argument(
        "--out",
        default="site",
        metavar="DIR",
        help="output directory, relative to this file (default: site). "
        "Use --out docs to build the publishable tree GitHub Pages serves.",
    )
    args = ap.parse_args()

    global OUT, VERS
    OUT = (ROOT / args.out).resolve()
    VERS = read_versions()

    if not WIKI.is_dir():
        print(f"error: {WIKI} does not exist", file=sys.stderr)
        return 1
    if args.clean and OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True, exist_ok=True)
    # GitHub Pages runs Jekyll over branch content by default; this opts out
    (OUT / ".nojekyll").write_text("", encoding="utf-8")

    pages: list[Page] = []
    for src in sorted(WIKI.rglob("*.md")):
        rel = src.relative_to(WIKI).as_posix()
        key = re.sub(r"\.md$", "", rel)
        pages.append(Page(source=src, rel=rel, key=key, url=key + ".html"))
    if not pages:
        print(f"error: no markdown found under {WIKI}", file=sys.stderr)
        return 1

    for p in pages:
        p.raw = p.source.read_text(encoding="utf-8")
        p.title = first_heading(p.raw) or Path(p.key).name.replace("-", " ").title()

    resolver = Resolver(pages)

    for p in pages:
        body_src = p.raw
        # drop the leading H1: the template renders the title
        body_src = re.sub(r"\A\s*#\s+.*?\n", "", body_src, count=1)
        body_src = expand_wikilinks(p, body_src, resolver)
        md = markdown.Markdown(extensions=MD_EXTENSIONS, extension_configs=MD_CONFIG)
        p.body = md.convert(body_src)
        if p.key == "index":
            cards = landing_sections_html(pages)
            p.body = re.sub(
                r"<p>\s*<!--\s*landing-sections\s*-->\s*</p>", lambda _: cards, p.body
            )
            p.body = p.body.replace("<!-- landing-sections -->", cards)
        p.toc = getattr(md, "toc", "")

    for p in pages:
        if p.outbound:
            for key in p.outbound:
                for q in pages:
                    if q.key == key:
                        q.backlinks.add(p.key)

    # write pages
    for p in pages:
        dest = OUT / p.url
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(render_page(p, pages), encoding="utf-8")

    (OUT / "all.html").write_text(render_all_page(pages), encoding="utf-8")
    (OUT / "graph.html").write_text(render_graph_page(pages), encoding="utf-8")

    # assets: static/ copied verbatim, plus generated syntax colours
    assets = OUT / "assets"
    if assets.exists():
        shutil.rmtree(assets)
    shutil.copytree(STATIC, assets)
    # Two colour sets, one file. The site picks a theme with html[data-theme="dark"],
    # and the prefixed dark selectors outrank the light ones without needing !important.
    light = HtmlFormatter(style="friendly").get_style_defs(".codehilite")
    dark = HtmlFormatter(style="native").get_style_defs('html[data-theme="dark"] .codehilite')
    (assets / "pygments.css").write_text(
        light
        + "\n"
        + dark
        + '\nhtml[data-theme="dark"] .codehilite{background:var(--code-bg)}\n'
        + 'html[data-theme="dark"] .codehilite .err{color:#ff7b72;border-color:#ff7b72}\n',
        encoding="utf-8",
    )

    # search index
    index = [
        {
            "t": p.title,
            "p": p.url,
            "b": plain_text(p.raw)[:4000],
        }
        for p in pages
    ]
    (OUT / "search-index.json").write_text(
        json.dumps(index, ensure_ascii=False), encoding="utf-8"
    )

    # graph data
    degree = {p.key: len(p.backlinks) for p in pages}
    graph = {
        "nodes": [
            {"id": p.key, "title": p.title, "url": p.url, "degree": degree[p.key]}
            for p in pages
        ],
        "edges": [[p.key, k] for p in pages for k in sorted(p.outbound)],
    }
    (OUT / "graph.json").write_text(json.dumps(graph, ensure_ascii=False), encoding="utf-8")

    # copy non-markdown through (images, data, pdfs)
    for item in WIKI.rglob("*"):
        if item.is_file() and item.suffix.lower() != ".md":
            dest = OUT / item.relative_to(WIKI)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, dest)

    broken = sum(p.body.count('class="wl-broken"') for p in pages)
    print(f"built {len(pages)} pages -> {OUT}")
    if not VERS["minecraft"] and not VERS["pack"]:
        print("  note: no VERSIONS file, pages carry no version", file=sys.stderr)
    else:
        live = production_version()
        drift = [
            (k, VERS[k], live[k])
            for k in ("minecraft", "neoforge", "pack")
            if live.get(k) and VERS[k] and live[k] != VERS[k]
        ]
        for key, mine, theirs in drift:
            print(
                f"  warning: {key} {mine} in VERSIONS, but the server repo's prod branch is at {theirs}",
                file=sys.stderr,
            )
        if not drift:
            tail = " (matches the server repo's prod branch)" if live else ""
            print(f"  minecraft: {VERS['minecraft']}{tail}")
            print(f"  pack: {VERS['pack']}{tail}")
    print(f"  links: {sum(len(p.outbound) for p in pages)} resolved, {broken} broken")
    print(f"  start: python3 -m http.server 8099 -d {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
