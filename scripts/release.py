#!/usr/bin/env python3
"""Builds a versioned release of the library: a ZIP with every picture + a Polish/English catalogue, and release notes.

Every sync that changes the pictures becomes a GitHub release (.github/workflows/sync.yml), so anyone who preferred an
earlier version of a picture can download that whole earlier package from the Releases page.

  python3 scripts/release.py            # → dist/pastelki-<version>.zip, dist/notes.md, prints the tag
  python3 scripts/release.py --tag v…   # force a version

Version = the release date, `v2026.12.10`; a second release the same day gets `v2026.12.10.2`, and so on.
The ZIP holds only Polish and English (Bob 2026-12-10): svg/, catalog.json and catalog.csv reduced to pl + en,
LICENSE, NOTICE.md and a short README. The full 17-language catalogue stays in the repository.
Notes compare catalog.json with the previous release tag: added, updated (new version) and removed pictures.
Python standard library only.
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import io
import json
import os
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
LANGS = ("pl", "en")
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # stable ZIP entries (same files → same bytes)


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=False).stdout.strip()


def next_tag(today: dt.date) -> str:
    base = f"v{today:%Y.%m.%d}"
    tags = set(git("tag", "--list", f"{base}*").split())
    if base not in tags:
        return base
    n = 2
    while f"{base}.{n}" in tags:
        n += 1
    return f"{base}.{n}"


def previous_tag() -> str:
    tags = [t for t in git("tag", "--list", "v20*", "--sort=-creatordate").split() if t]
    return tags[0] if tags else ""


def slim(catalog: dict, tag: str) -> dict:
    """the catalogue with only Polish and English names"""
    items = []
    for it in catalog["items"]:
        x = {k: v for k, v in it.items() if k != "title"}
        x["title"] = {l: it["title"].get(l, "") for l in LANGS}
        items.append(x)
    cats = [{**c, "names": {l: c.get("names", {}).get(l, "") for l in LANGS}} for c in catalog.get("categories", [])]
    return {**catalog, "release": tag, "languages": list(LANGS), "categories": cats, "items": items}


def csv_text(cat: dict) -> str:
    out = io.StringIO()
    cols = ["slug", "category", "title_pl", "title_en", "tags_pl", "color", "color_hex", "version", "updated_at",
            "license", "file", "page_url", "raw_url"]
    w = csv.writer(out, lineterminator="\n")
    w.writerow(cols)
    for it in cat["items"]:
        w.writerow([it.get("slug"), it.get("category"), it["title"]["pl"], it["title"]["en"],
                    ";".join(it.get("tags_pl") or []), it.get("color"), it.get("color_hex"), it.get("version"),
                    it.get("updated_at"), it.get("license"), it.get("file"), it.get("page_url"), it.get("raw_url")])
    return out.getvalue()


def readme(tag: str, count: int) -> str:
    return f"""# Pastelki {tag}

{count} gentle SVG pictures for children aged 2–6 · {count} łagodnych obrazków SVG dla dzieci w wieku 2–6 lat.

- `svg/<category>/<slug>.svg` — the pictures / obrazki
- `catalog.json`, `catalog.csv` — names in Polish and English, category, tags, colour, version / nazwy po polsku
  i angielsku, kategoria, tagi, kolor, wersja

MIT licence (LICENSE, NOTICE.md) — free for any use, also commercial / do dowolnego użytku, także komercyjnego.
Newest version and all 17 languages / najnowsza wersja i 17 języków: https://github.com/tobob/pastelki-assets ·
https://pastelki.club
"""


def entry(z: zipfile.ZipFile, name: str, data: bytes) -> None:
    info = zipfile.ZipInfo(name, FIXED_TIME)
    info.compress_type = zipfile.ZIP_DEFLATED
    info.external_attr = 0o644 << 16
    z.writestr(info, data)


def notes(tag: str, prev: str, now: dict) -> str:
    title = lambda it: f"{it['title'].get('pl', '')} / {it['title'].get('en', '')}"  # noqa: E731
    lines = [f"Pastelki {tag}: {now['count']} pictures (SVG, MIT). ZIP: Polish + English catalogue.", ""]
    old: dict = {}
    if prev:
        raw = git("show", f"{prev}:catalog.json")
        try:
            old = {i["slug"]: i for i in json.loads(raw)["items"]}
        except (ValueError, KeyError):
            old = {}
    cur = {i["slug"]: i for i in now["items"]}
    if not prev:
        lines.append("First versioned release of the library.")
    else:
        added = [cur[s] for s in sorted(cur) if s not in old]
        updated = [cur[s] for s in sorted(cur) if s in old and cur[s].get("version") != old[s].get("version")]
        removed = [old[s] for s in sorted(old) if s not in cur]
        lines.append(f"Changes since {prev}: {len(added)} new, {len(updated)} updated, {len(removed)} removed.")
        for head, group, fmt in (
            ("New pictures", added, lambda it: f"- `{it['slug']}` — {title(it)}"),
            ("Updated pictures", updated, lambda it: f"- `{it['slug']}` — {title(it)} (v{old[it['slug']].get('version')} → v{it.get('version')})"),
            ("Removed pictures", removed, lambda it: f"- `{it['slug']}` — {title(it)}"),
        ):
            if group:
                lines += ["", f"### {head}", *[fmt(it) for it in group]]
    lines += ["", "Previous versions stay available below, each with its own ZIP."]
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag")
    a = ap.parse_args()
    catalog = json.loads((ROOT / "catalog.json").read_text("utf-8"))
    tag = a.tag or next_tag(dt.datetime.now(dt.timezone.utc).date())
    prev = previous_tag()
    cat = slim(catalog, tag)
    DIST.mkdir(exist_ok=True)
    zpath = DIST / f"pastelki-{tag}.zip"
    top = f"pastelki-{tag}"
    with zipfile.ZipFile(zpath, "w") as z:
        for it in sorted(cat["items"], key=lambda i: i["file"]):
            entry(z, f"{top}/{it['file']}", (ROOT / it["file"]).read_bytes())
        entry(z, f"{top}/catalog.json", (json.dumps(cat, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
        entry(z, f"{top}/catalog.csv", csv_text(cat).encode("utf-8"))
        for f in ("LICENSE", "NOTICE.md"):
            if (ROOT / f).exists():
                entry(z, f"{top}/{f}", (ROOT / f).read_bytes())
        entry(z, f"{top}/README.md", readme(tag, cat["count"]).encode("utf-8"))
    (DIST / "notes.md").write_text(notes(tag, prev, catalog), "utf-8")
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write(f"tag={tag}\nzip={zpath.relative_to(ROOT)}\n")
    print(tag, zpath.relative_to(ROOT), f"{zpath.stat().st_size // 1024} KB", f"previous={prev or '-'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
