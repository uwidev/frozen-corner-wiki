# Cirno's Frozen Corner: player wiki

A browsable website for players of the Minecraft server in `~/in/minecraft`. It covers the systems
you actually interact with, and it links out to upstream mod documentation instead of repeating it.

Built from plain markdown with `build.py`. No framework, no database, no daemon.

![The home page](screenshots/home.png)

## Read it

```sh
./serve.sh          # http://127.0.0.1:8099
```

Or open `site/index.html` directly. The site is static; any web server will do.

## Rebuild after editing

```sh
python3 build.py --clean              # local preview -> site/ (gitignored)
python3 build.py --out docs --clean   # publishable tree -> docs/ (committed)
```

Dependencies are `python-markdown` and `pygments`, both already present.

## Publish to GitHub Pages

The site is static and every link is relative, so it works at `user.github.io/<repo>/` without a
custom domain. `docs/` is the published tree; `site/` is a throwaway local build.

Writing happens on the local `dev` branch, which is never pushed. `prod` is what players see, and
`docs/` is rebuilt on `prod` only:

```sh
git switch dev
# write and preview with python3 build.py --clean and ./serve.sh
tools/publish.sh
```

`tools/publish.sh` refuses to publish a broken wikilink or a version warning, merges `dev` into
`prod`, rebuilds `docs/`, commits it, pushes, and returns to `dev`. The manual equivalent is
`python3 build.py --out docs --clean` on `prod` followed by a commit and
`GIT_SSH_COMMAND='ssh -F /home/timmy/.ssh/config' git push origin prod`.

The whole loop, including how a batch of new mods gets covered, is in `WORKFLOW.md`.

Then set **Settings, Pages, Source: Deploy from a branch, branch `prod`, folder `/docs`** once, and
every later push republishes.

The build writes `.nojekyll` into the output so Pages serves the files verbatim instead of running
them through Jekyll. There is no CI: the generated HTML is committed.

Only `prod` publishes, to https://uwidev.github.io/frozen-corner-wiki/. `dev` is where the next
release's wiki text waits, so unreleased tuning never tells players about a server they cannot join
yet.

What is deliberately not published: this README, `build.py`, `wiki/` sources, and `screenshots/`.
Only `docs/` is served, so the repo can stay a normal working repo.

## How the wiki is organised

The structure mirrors the in-game **Cirno's Field Guide** so that the two never disagree about how to
describe the same thing.

| Folder | Covers |
| --- | --- |
| `/` | Home (the landing page with section cards). `mods.md` is the mods reference and leads the Mods group |
| `start/` | Client setup, first day, the six habits, survival recipes |
| `guides/` | Starting points into combat, fishing, farming and cooking, and expeditions |
| `systems/` | Cold, heat, thirst, stamina, food, death, travel, combat, inventory, the world, hazards, the map, boss respawn and raid bosses |
| `mods/` | One article per user-facing mod that needs explaining: the winter mods, Youkai's Feasts, Mowzie's Mobs, Lootr, Bountiful, the Touhou mods, Wilder Nature, Comforts, Immersive Melodies |
| `reference/` | Server settings, custom layer, mod inventory, custom items, commands, fair play, changelog |
| `optional/` | Voice chat, visual tweaks |

`guides/` is the one deliberate addition to the book's shape. The book explains how the world
works; the guides suggest what to get into next, and stop early so the mods still have surprises.

The sidebar collapses each folder into a section, and only one section is open at a time. The group
holding the current page opens, and the last opened group is remembered in the browser. Pages nested
more than one folder deep, such as the `reference/items/` pages, are left out of the sidebar and
reached from their parent page so the nav stays short.

## The rule about external wikis

Most of the 103 mods have their own documentation. This wiki does not duplicate it.

- If a mod has **good upstream docs**, the page links to them and only documents what this server
  changes. The Waystones page is the clearest example: free travel and per-player discovery are our
  settings, not the mod's defaults.
- If the docs are **thin, absent, or pre-1.21**, this wiki carries the explanation. Better Combat and
  Shield Expansion are here because their wikis are effectively empty.
- If the docs are **good but old**, the page links with a drift warning. The Tough As Nails wiki
  predates the 1.21 port, so its numbers lose to ours.

`wiki/mods.md` is the index for all of it, split by which case each mod falls into, and it links
each mod to either its article here or its upstream docs. The `wiki/mods/` folder holds the articles
themselves: a mod gets one when its docs are thin, absent, out of date, or when the useful version is
the one this server runs. Mods whose docs are good stay out of it entirely.

## Authoring

Ordinary markdown, with two conveniences:

- `[[Page Title]]` wikilinks resolve by path, filename or title, so moving a page does not break
  inbound links. Unresolved links render red with a dashed underline and are counted by the build.
- Fenced ` ```mermaid ` blocks render as diagrams.

A wikilink wrapped across two lines is joined before resolution, so reflowing a paragraph does not
silently turn a link back into text.

Both the header title and the sidebar come from the markdown itself. `GROUP_ORDER` and `GROUP_LABELS`
in `build.py` control how the folders appear in the sidebar, `NAV_ORDER` controls the order inside a
group, and `NAV_LABELS` can shorten a page's sidebar label. `PINNED_PAGES` fills the pane at the
bottom of the sidebar, which stays visible while the nav scrolls; today it holds just the Changelog.

The landing page inserts its section cards at the `<!-- landing-sections -->` marker in
`wiki/index.md`, built from `LANDING_SECTIONS` in `build.py`. Each card lists the pages a player is
most likely to want, so the landing page and the sidebar never drift apart.

## Versioning

`VERSIONS` pins three values:

```
minecraft = 1.21.1
neoforge = 21.1.268
pack = 1.5.5
```

The game version is the one a joining player must install, and it is pinned in the sidebar on every
page as a badge next to the site name. The pack version appears in the footer chips. Both are
production's numbers, not the branch checked out: while a release is prepared on the server's `dev`
branch, the wiki keeps showing the version players are actually running.

The build checks all three against the server repo's `prod` branch (it reads
`prod:tools/build_mrpack.py`, taking the `VERSION` constant and the dependency block) and warns once
per field that disagrees. If the server repo is not next to this one, the check is skipped silently.

```sh
python3 build.py --out docs --clean
#   minecraft: 1.21.1 (matches server prod)
#   pack: 1.1.1 (matches server prod)
```

The wiki never bumps its own number. It follows a release cut, in the same change that publishes the
release notes.

## Where the facts come from

The content is derived from the server repository's own documentation, in this order of authority:

1. `GUIDE.md` and the in-game Patchouli book, which are the player-facing voice
2. `SERVER-DIFF.md` and `CUSTOMIZATIONS.md` for what is configured and why
3. `PLAYER_MODS.md`, `FROSTGRAVE.md` and `STAMINA_TUNING.md` for the systems written for this server

If the server changes, those files change first. Then rebuild this wiki.

## Files

| Path | What it is |
| --- | --- |
| `build.py` | The generator |
| `WORKFLOW.md` | The loop: branches, mod batches, gates, version cuts |
| `tools/mod-facts.py` | Dumps items, recipes and advancements out of a mod jar |
| `tools/mod-coverage.py` | Reports which pack mods have an article, a mention, or neither |
| `tools/coverage-ignore.txt` | Mods that need no wiki mention, with the reason |
| `tools/check-links.py` | HTTP-checks every external link |
| `tools/publish.sh` | Gated merge to `prod`, docs rebuild, push |
| `tools/templates/mod-article.md` | The article skeleton |
| `wiki/` | All content, 70 pages |
| `static/` | CSS and JS, as real files rather than embedded strings |
| `tools/smoke-graph.mjs` | Graph layout regression test |
| `site/` | Local preview build, gitignored |
| `docs/` | Published tree for GitHub Pages, committed |
| `VERSIONS` | Pinned game and pack versions, checked against the server's `prod` |
| `screenshots/` | Images used by this README |
