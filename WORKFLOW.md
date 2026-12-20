# Wiki workflow

How pages get written, how a batch of new mods gets covered, and how the site gets published. The
same loop is used for a normal content change and for a version cut.

## Branches

| Branch | What it is | Published |
| --- | --- | --- |
| `dev` | All writing and staging. Local only, never pushed. | no |
| `prod` | The local branch that gets published. A publish makes it equal to `origin/prod`. | no |
| `origin/prod` | What players see. Pages serves it and `/docs`. | yes |

`dev` is local on purpose: a half-written page, a wrong fact or a broken link never reaches the site
because nothing on `dev` is published. `prod` only ever receives a merge that already built clean.

**`docs/` is generated on `prod` only.** Never run `python3 build.py --out docs` while on `dev`;
that dirties the tree with HTML that will conflict at the next merge. Preview with `--clean`, which
writes `site/` (gitignored).

If `docs/` ever goes dirty on `dev`, drop the changes: `git checkout -- docs`.

## The everyday loop

```sh
cd ~/in/minecraft/deepwiki
git switch dev

# edit or add pages under wiki/

python3 build.py --clean    # site/ preview, prints link and version checks
./serve.sh                  # http://127.0.0.1:8099

python3 tools/check-links.py   # only needed when a page gained an external link

git add -A
git -c commit.gpgsign=false commit -m "Explain the thing"
```

That is the whole everyday loop: writing lands on `dev` and stays unpublished. Publishing is a
release act, because `dev` may already describe the next batch. It happens after the cut and after
the deploy (see "A version cut"), so the site goes live with the server it describes.

A session ends with the text committed on `dev`, not with a publish. The site is allowed to lag the
repo between releases; it is not allowed to describe features players cannot see.

`tools/publish.sh` refuses a dirty tree, a broken wikilink or a version warning. On success it
merges `dev` into the local `prod`, rebuilds `docs/`, commits the site, pushes local `prod` to
`origin/prod`, creates the wiki tag `vX.Y.Z` when the game repo has that tag, pushes the tag, and
returns you to `dev` with `prod` merged back in. Local `prod` and `origin/prod` are separate refs:
an unpushed commit is not on the site yet, and `cfc status` reports how far apart they are.

Manual equivalent, if the script is ever unavailable:

```sh
python3 build.py --clean                       # gate: 0 broken, no warning
git switch prod && git merge --no-ff dev
python3 build.py --out docs --clean
git add -A docs && git -c commit.gpgsign=false commit -m "Rebuild published site"
GIT_SSH_COMMAND='ssh -F /home/timmy/.ssh/config' git push origin prod
git tag -a vX.Y.Z -m "Wiki for game version X.Y.Z"    # only when the game repo has it
GIT_SSH_COMMAND='ssh -F /home/timmy/.ssh/config' git push origin vX.Y.Z
git switch dev && git merge --ff-only prod
```

## Corrections after a release

Once `dev` carries the next batch, a normal publish would ship text about unreleased features. A
fix or an addition for the version players are on goes on `prod` instead:

```sh
git switch prod
# edit the page
cfc wiki hotfix -m "docs: the heat radius is 8, not 12"
```

That builds the site, commits `wiki/` and `docs/` on `prod`, pushes, merges `prod` back into `dev`,
and returns you to `dev`. It never moves the tag and never changes `VERSIONS`; the release stays
pinned and the next publish carries the fix. Only `wiki/` and `static/` may change; tooling edits
are refused and are committed separately. `--dry-run` builds and lists the files without writing.

This mirrors a live server fix: production is corrected, then the repo catches up.

## After a mod batch or a version bump

This is the part that was rebuilt by hand for the 13 mod articles, now scripted.

### 1. Refresh the pack list

In `~/in/minecraft`, the pack is rebuilt from `work/client_entries.json` by
`tools/build_mrpack.py`. That file is the source of truth for what is in the pack, so the wiki reads
it directly.

### 2. Find what is uncovered

```sh
cd ~/in/minecraft/deepwiki
python3 tools/mod-coverage.py
```

It reports four buckets and lists every mod in the last one:

| Bucket | Meaning | Action |
| --- | --- | --- |
| article | A page in `wiki/mods/` covers it | nothing |
| triaged | Named in `mods.md` or an article body | nothing |
| ignored | On `tools/coverage-ignore.txt` | nothing |
| missing | No mention anywhere | triage it now |

It also lists pages whose mod is no longer in the pack, which is what a removal looks like.

### 3. Triage every missing mod

| The mod is... | Put it... |
| --- | --- |
| User-facing, non-trivial, and upstream docs are thin, absent, or out of date | An article in `wiki/mods/` |
| A mechanic that one system page already owns (combat, cold, map, food) | A row in the "Explained inside a system page" table in `mods.md` |
| A library, API, performance mod, shader loader, or a self-evident audio/visual tweak | `tools/coverage-ignore.txt` |
| Good upstream docs and nothing server-specific | The upstream table in `mods.md` |
| Trivial or decorative, but still visible to a player | The "No documentation worth reading" table in `mods.md` |

The test for an article is not "is it big" but "would a player get stuck or miss the point without
it". Quark and Supplementaries are big and get no article because their docs are good. Comforts is
small and gets one because a sleeping bag that does not set your spawn looks like a bug.

### 4. Gather facts before writing

Authority order, highest first:

1. This server's own docs: `GUIDE.md`, `AGENTS.md`, `CHANGELOG.md`, `CUSTOMIZATIONS.md`,
   `SERVER-DIFF.md`, `PLAYER_MODS.md`, and the datapack or config a system lives in.
2. The live config for the pack: `~/in/minecraft/server/config/`.
3. The jar itself: item and block names, recipes, advancements, tags.
4. The Modrinth description body (the API, not the rendered page).
5. A community wiki, last, and only with a drift warning in the article.

Dump a jar with the helper:

```sh
python3 tools/mod-facts.py winteroverhaul items      # item and block catalogue
python3 tools/mod-facts.py winteroverhaul recipes    # recipe id, type, ingredients, result
python3 tools/mod-facts.py winteroverhaul adv        # advancement titles and descriptions
python3 tools/mod-facts.py winteroverhaul lang       # other translation keys, config text
python3 tools/mod-facts.py winteroverhaul tree       # data/ and assets/ file listing
```

The name can be a path or a fragment of a jar in `~/in/minecraft/server/mods`. `adv` is the fastest
way to find the entry points a mod expects a player to follow.

The Modrinth body, which is often more current than a wiki:

```sh
curl -s "https://api.modrinth.com/v2/project/<slug>" | python3 -c \
  'import json,sys; print(json.load(sys.stdin)["body"])'
```

Check the server config before claiming a default. A surprising number of "this mod does X" statements
are really "this server set it to X".

### 5. Write the article

Copy `tools/templates/mod-article.md` to `wiki/mods/<slug>.md`, where `<slug>` is the slug in
`work/client_entries.json`. The filename is what `tools/mod-coverage.py` matches against, so do not
improvise it.

The shape is the one every article already uses: what it is, what it adds, the items, how it works,
how it fits here, read more upstream, related. "How it fits here" is the section that makes the page
worth having; link the system pages instead of explaining them again.

House style: second person, plain sentences, no emoji, no em dashes, short tables, nothing deeper
than `###`.

### 6. Wire it in

- Add a row to the right section of `wiki/mods.md`.
- Add inbound links where a player would arrive: `wiki/guides/index.md` and the system page the mod
  touches (a "see [[X]]" line is enough; do not copy the catalog). If the mod deserves a spot on the
  landing page, add its key to `LANDING_SECTIONS` in `build.py`; the card labels and links are
  generated from there, so do not hand-write HTML in `wiki/index.md`.
- If the page belongs at a particular spot in the sidebar, add its key (the path without `.md`) to
  `NAV_ORDER` in `build.py`. Unlisted pages fall in after the ordered ones, by title, so nothing
  goes missing. Groups are collapsible one at a time, and the current page's group opens on its own.
- If a page's sidebar label should differ from its H1 (the section overview pages use "Overview"),
  add it to `NAV_LABELS` in `build.py`.
- Pages nested more than one folder deep are hidden from the sidebar; link them from their parent
  page so they are still reachable.
- If players should reach a page from any page, add its key to `PINNED_PAGES` in `build.py`. The
  pinned pane sits at the bottom of the sidebar and does not scroll with the nav; it currently
  holds just the Changelog. Keep it short: every pin takes room from the nav on a short screen.
- If the mod changes a first move, update the guide that recommends it.

### 7. Update the counts

- `README.md`: the page count in the Files table.
- `wiki/mods.md`: the mod total in the opening line, if the pack size changed.
- `VERSIONS`: only at a cut, and only with the number the user gave.

### 8. Gate and publish

```sh
python3 build.py --clean                     # 0 broken, no version warning
python3 tools/mod-coverage.py --strict       # 0 missing
python3 tools/check-links.py                 # all external links ok
tools/publish.sh                             # or WIKI_STRICT_COVERAGE=1 tools/publish.sh
```

## A version cut

The wiki follows the server, it does not lead it.

1. The server release is cut first: `prod` moves and `vX.Y.Z` is tagged in the game repo.
2. On wiki `dev`, set `pack` in `VERSIONS` to the new number, with `cfc bump X.Y.Z` or by hand.
   Update `minecraft` or `neoforge` too if the release changed them. The values must equal the
   server's `prod`, never the branch checked out there.
3. Run the mod-batch pass if the release added or removed mods.
4. The server is deployed. Then publish: `cfc wiki publish` merges `dev` into `prod`, rebuilds
   `docs/`, pushes, and creates and pushes the tag `vX.Y.Z` on the published commit. The tag names
   the text players can read for that release.

Publishing after the cut means the pin and the server's `prod` already agree, so no drift flag is
needed. Publishing after the deploy means the site never advertises a version the server is not
running.

Never bump a version because a page or a jar changed. The number moves when the user names it.

The badge is the production server's version, not the branch checked out anywhere. While production
runs a fix ahead of the server repo's `prod`, `VERSIONS` is legitimately ahead too and the build
warns; acknowledge that at publish (`--allow-drift`) rather than dragging the number back.

## Gates, and what each one catches

| Gate | Catches |
| --- | --- |
| `build.py --clean` reports `0 broken` | A `[[Wikilink]]` to a page that does not exist, or one that was renamed |
| `build.py` prints no `warning:` | `VERSIONS` disagreeing with the server's `prod` (or acknowledged, see below) |
| `tools/mod-coverage.py --strict` | A mod nobody has decided about |
| `tools/check-links.py` | A dead external URL |
| `git status` clean before publish | Forgetting to commit the page you just wrote |

## Troubleshooting

- **`gpg failed to sign the data`**: this host signs commits but the sandbox has no key. Commit with
  `git -c commit.gpgsign=false commit`, or `git commit --no-gpg-sign`.
- **`Bad owner or permissions` on push**: prefix network commands with
  `GIT_SSH_COMMAND='ssh -F /home/timmy/.ssh/config'`.
- **A new page 404s on the live site right after a push**: Pages takes a minute or two. Confirm the
  file is in `origin/prod` with `git ls-tree -r --name-only origin/prod | grep docs/mods/`, then wait.
- **A version warning at publish**: `VERSIONS` says one thing, the server's `prod` says another. Fix
  `VERSIONS` when the wiki is stale. The expected case is production running a fix ahead of the
  server repo's `prod`: the badge tracks production, the warning is real, and
  `tools/publish.sh --allow-drift` acknowledges it (`WIKI_ALLOW_VERSION_DRIFT=1` still works for
  scripts). That flag is for a known, named gap, never for "the number looked wrong".
- **A link returns 403 to the checker but works in a browser**: the checker already falls back to
  curl. If a host blocks both, replace the link with one that serves.
- **`docs/` conflicts at merge**: it should not happen, because `dev` never commits `docs/`. If it
  does, take `prod`'s version: `git checkout --ours docs && git add -A docs`.

## Files

| Path | What it is |
| --- | --- |
| `wiki/` | The markdown sources, one page per file |
| `wiki/mods/` | Per-mod articles, filename equals the mod slug |
| `build.py` | The generator: markdown to `site/` or `docs/`, plus the checks |
| `docs/` | The published tree, generated on `prod` only |
| `site/` | Local preview, gitignored |
| `VERSIONS` | Pinned game, loader and pack versions |
| `tools/mod-facts.py` | Jar fact dumper |
| `tools/mod-coverage.py` | Pack versus wiki coverage report |
| `tools/coverage-ignore.txt` | Mods that need no mention, with the reason |
| `tools/check-links.py` | External link check |
| `tools/publish.sh` | The gated publish and tag; `cfc wiki hotfix` is the post-release path |
| `tools/templates/mod-article.md` | Article skeleton |
