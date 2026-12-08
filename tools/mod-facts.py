#!/usr/bin/env python3
"""Dump player-facing facts out of a mod jar.

Usage:
    python3 tools/mod-facts.py <jar-or-name> [items|recipes|adv|lang|tree]

<jar-or-name> is either a path to a jar, or a fragment of a jar name in the
server mods folder. Modes:

    items    every item.* and block.* translation key (the item catalogue)
    recipes  recipe id, type, ingredients and result
    adv      advancement titles and descriptions (player-facing entry points)
    lang     every other translation key, minus item/block ones
    tree     data/ and assets/ file listing, for finding configs and tags

Recipes and advancements are the two cheapest sources of truth for an article:
recipes tell you what a player can make, advancements tell you what the mod
expects them to do first.
"""

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

DEFAULT_MODS = Path.home() / "in" / "minecraft" / "server" / "mods"


def resolve_jar(arg: str, mods_dir: Path) -> Path:
    p = Path(arg).expanduser()
    if p.is_file():
        return p
    if not mods_dir.is_dir():
        sys.exit(f"mods folder not found: {mods_dir} (pass --mods-dir)")
    target = re.sub(r"[^a-z0-9]", "", arg.lower())
    hits = sorted(
        j for j in mods_dir.glob("*.jar")
        if target and target in re.sub(r"[^a-z0-9]", "", j.name.lower())
    )
    if not hits:
        sys.exit(f"no jar matching {arg!r} in {mods_dir}")
    if len(hits) > 1:
        names = "\n  ".join(h.name for h in hits)
        sys.exit(f"ambiguous jar name {arg!r}, be more specific:\n  {names}")
    return hits[0]


def ingredients(v):
    if isinstance(v, list):
        return [ingredients(e) for e in v]
    if isinstance(v, dict):
        if "item" in v:
            return v["item"].split(":")[-1]
        if "tag" in v:
            return "#" + v["tag"].split(":")[-1]
        if "items" in v:
            return [i.split(":")[-1] for i in v["items"]]
        return {k: ingredients(x) for k, x in v.items() if k in ("key", "ingredients")}
    return str(v)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("jar")
    ap.add_argument("mode", nargs="?", default="items", choices=["items", "recipes", "adv", "lang", "tree"])
    ap.add_argument("--mods-dir", default=str(DEFAULT_MODS))
    args = ap.parse_args()

    jar = resolve_jar(args.jar, Path(args.mods_dir))
    z = zipfile.ZipFile(jar)
    names = z.namelist()

    def load(path):
        try:
            return json.loads(z.read(path))
        except Exception:
            return None

    lang = {}
    for n in names:
        if re.match(r"assets/[^/]+/lang/en_us\.json$", n):
            lang.update(load(n) or {})

    def resolve(node):
        if isinstance(node, dict):
            if "translate" in node:
                return lang.get(node["translate"], node["translate"])
            if "text" in node:
                return node["text"]
            return str(node)
        return node

    print(f"JAR {jar.name}")

    if args.mode == "items":
        keys = [(k, v) for k, v in lang.items() if k.startswith(("item.", "block."))]
        print(f"{len(keys)} item/block keys")
        for k, v in sorted(keys):
            print(f"  {k} = {v}")

    elif args.mode == "recipes":
        count = 0
        for n in sorted(names):
            if not n.endswith(".json") or not ("/recipe/" in n or "/recipes/" in n):
                continue
            d = load(n)
            if not d:
                continue
            count += 1
            kind = d.get("type", "?").split(":")[-1]
            res = d.get("result")
            if isinstance(res, dict):
                res = res.get("id") or res.get("item") or str(res)
            elif isinstance(res, list):
                res = [(x.get("id") or x.get("item")) if isinstance(x, dict) else x for x in res]
            ings = d.get("ingredients") or d.get("key") or d.get("input") or d.get("template")
            print(f"  [{kind}] {n.split('/')[-1][:-5]}  <- {ingredients(ings) if ings else ''}  => {res}")
        print(f"{count} recipes")

    elif args.mode == "adv":
        count = 0
        for n in sorted(names):
            if "/advancement" not in n or not n.endswith(".json"):
                continue
            d = load(n)
            if not d or not d.get("display"):
                continue
            count += 1
            title = resolve(d["display"].get("title"))
            desc = resolve(d["display"].get("description"))
            print(f"  {n.split('/')[-1][:-5]}: {title} | {desc}")
        print(f"{count} advancements")

    elif args.mode == "lang":
        for k, v in sorted(lang.items()):
            if not k.startswith(("item.", "block.")):
                print(f"  {k} = {v}")

    else:
        for n in sorted(names):
            if n.endswith((".json", ".toml")) and ("data/" in n or "assets/" in n):
                print(f"  {n}")


if __name__ == "__main__":
    main()
