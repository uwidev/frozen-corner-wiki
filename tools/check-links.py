#!/usr/bin/env python3
"""HTTP-check every external link in the wiki sources.

Usage:
    python3 tools/check-links.py [--timeout SECONDS] [--jobs N] [--quiet]

Exits non-zero when any link fails, so it can gate a publish. Links that
return a 403 to a HEAD request are retried with GET, because a few hosts
refuse HEAD.

Internal [[wikilinks]] are not checked here; build.py reports those.
"""

import argparse
import concurrent.futures
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI = ROOT / "wiki"
URL_RE = re.compile(r"https?://[^\s)<>\]\"']+")
UA = "Mozilla/5.0 (compatible; frozen-corner-wiki link check)"


def collect() -> dict[str, list[str]]:
    """url -> the files that use it."""
    found: dict[str, list[str]] = {}
    for path in sorted(WIKI.rglob("*.md")):
        for raw in URL_RE.findall(path.read_text()):
            url = raw.rstrip(".,;:")
            found.setdefault(url, []).append(str(path.relative_to(ROOT)))
    return found


def probe(url: str, timeout: float) -> tuple[str, int | str]:
    """urllib first, then curl. Some hosts (Cloudflare) reject urllib's
    fingerprint while serving curl normally."""
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return url, resp.status
    except urllib.error.HTTPError as e:
        urllib_status: int | str = e.code
    except Exception as e:  # noqa: BLE001 - report anything as a failure
        urllib_status = type(e).__name__

    try:
        out = subprocess.run(
            ["curl", "-s", "-o", "/dev/null", "-L", "-m", str(int(timeout)),
             "-A", UA, "-w", "%{http_code}", url],
            capture_output=True, text=True, timeout=timeout + 10,
        )
        code = out.stdout.strip()
        if code.isdigit():
            return url, int(code)
    except Exception:  # noqa: BLE001 - curl missing or timed out
        pass
    return url, urllib_status


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--timeout", type=float, default=20.0)
    ap.add_argument("--jobs", type=int, default=6)
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    links = collect()
    print(f"checking {len(links)} external links")

    bad = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futures = [pool.submit(probe, url, args.timeout) for url in links]
        for fut in concurrent.futures.as_completed(futures):
            url, status = fut.result()
            ok = isinstance(status, int) and 200 <= status < 400
            if not ok:
                bad.append((url, status))
            elif not args.quiet:
                print(f"  {status} {url}")

    if bad:
        print(f"\n{len(bad)} broken:")
        for url, status in sorted(bad):
            print(f"  {status} {url}")
            for where in links[url]:
                print(f"      used in {where}")
        sys.exit(1)

    print(f"all {len(links)} links ok")


if __name__ == "__main__":
    main()
