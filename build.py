#!/usr/bin/env python3
"""Build the hub from catalogue.json: python3 build.py, then look, commit and push.

- index.html     which machine? (two doors), the newest things, a link to everything in the footer
- next/          the ZX Spectrum Next's games, then its demos, then how to play them
- spectrum/      the same for the original 48K and 128K Spectrum
- 404.html, robots.txt, sitemap.xml (every page of every site in the catalogue, from the *-site
  folders beside this one: rerun when a site gains a page)

The pages are written by this script: edit catalogue.json (a card), this file (words) or hub.css (looks),
never the .html. A catalogue entry: machine next|spectrum; kind game|demo; status out|test|soon; added, the
day it (or its version 1.0) came out, which orders "Newest"; needs, the memory it wants; go, the link's words.
Order in the file is the order on the page. Pictures come from the games' own sites, so they stay current.
"""
import html
import json
import os
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITES = Path(os.environ.get("NEXT_GAMES", Path.home() / "www/next-games"))
URL = "https://mikeynma.github.io/"
ALL = json.loads((HERE / "catalogue.json").read_text())
e = html.escape
ADDRESS = "".join(f"&#{ord(c)};" for c in "mikeynma@gmail.com")      # (as character codes: the simplest spam harvesters don't read them)
FEEDBACK = "".join(f"&#{ord(c)};" for c in "mailto:") + ADDRESS

MACHINES = {
    "next": dict(
        path="next/", nav="ZX Spectrum Next", door="ZX Spectrum Next",
        door_text="The modern Spectrum: faster, far more colours and sound, with games on an SD card.",
        title="Free ZX Spectrum Next games and demos to download",
        desc="Free games and demos for the ZX Spectrum Next, written from scratch in Z80 assembly: a wizard battle, a roguelike, a dungeon crawl, robot takeovers, a party RPG and more.",
        h1="Games and demos for the ZX Spectrum Next",
        lead="Written from scratch in Z80 assembly, and free to download. Copy one to your SD card, or play it in an emulator.",
        demos="To watch and listen to, not to play. Each page shows how it was done, with the code.",
        mosaic=["Hex Appeal", "Quazadroid", "The Affairs of Wizards", "Down and Back Again"]),
    "spectrum": dict(
        path="spectrum/", nav="Classic Spectrum", door="Classic Spectrum",
        door_text="The 1980s originals, 48K and 128K. Games and demos on tape, for a real machine or an emulator.",
        title="Free ZX Spectrum 48K and 128K games and demos to download",
        desc="Free new games and demos for the original ZX Spectrum 48K and 128K, as TZX and TAP tapes: a rock shooter, an RPG, a one-button runner, border effects and beeper music.",
        h1="Games and demos for the classic Spectrum",
        lead="New, free, and written from scratch in Z80 assembly for the 48K and 128K. They come as tapes, for a real Spectrum or an emulator.",
        demos="To watch and listen to, not to play: border effects, tape loaders and music. Each page shows how it was done.",
        mosaic=["INKWRIGHT", "Shardstorm", "PILOT TONE", "PRISM"]),
}
HOW = {
    "next": """<h3>On a real Next</h3>
<p>Most games are one <code>.nex</code> file: copy it to your SD card, pick it in the Browser and press ENTER. If a game comes as a zip, copy the whole folder out of it, as the game reads the files beside it.</p>
<h3>On a computer</h3>
<p>Open the <code>.nex</code> file in CSpect, a free emulator. Each game's page has its keys, and says what else it needs.</p>""",
    "spectrum": """<h3>On a computer</h3>
<p>Each one comes as <code>.tzx</code> and <code>.tap</code> tapes, a 48K one and a 128K one where they differ. Open them in an emulator such as Fuse, ZX Spin or Retro Virtual Machine. Many use our own tape loaders, which need the tape played in real time, so switch off instant and fast loading.</p>
<h3>On a real Spectrum</h3>
<p>Play the <code>.tzx</code> into it from a TZX player. Each page says which file is which.</p>""",
}
STATUS = {"out": "Free download", "test": "Free test build", "soon": "Coming soon"}


def some(machine, kind):
    return [g for g in ALL if g["machine"] == machine and g["kind"] == kind]


def count(n, word):
    return f"{n} {word}{'' if n == 1 else 's'}"


def shot(name):
    return next(g for g in ALL if g["name"] == name)["shot"]


def page(path, title, desc, body, ld, share, here=""):
    nav = "".join(f'<a href="/{m["path"]}"{" aria-current=" + chr(34) + "page" + chr(34) if k == here else ""}>{m["nav"]}</a>' for k, m in MACHINES.items())
    cols = "".join(f'<div><h2>{k.title()}s for the {"Next" if m == "next" else "classic Spectrum"}</h2><ul>' + "".join(f'<li><a href="/{g["path"]}">{e(g["name"])}</a></li>' for g in some(m, k)) + "</ul></div>"
                   for m in MACHINES for k in ("game", "demo"))
    robots = '<meta name="robots" content="noindex">\n' if path == "404.html" else f'<link rel="canonical" href="{URL}{path}">\n'
    return f"""<!doctype html>
<!-- written by build.py from catalogue.json: edit those, not this -->
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{URL}{path}">
<meta property="og:image" content="{URL}{share[0]}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(share[1])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#09090b">
<link rel="icon" href="/favicon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/geist-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/hub.css">
<script src="/count.js" defer></script>
{f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""}
</head>
<body>
<a class="skip" href="#main">Skip to the content</a>
<header class="top"><div class="wrap"><a class="home" href="/">Games for the Spectrum</a><nav aria-label="Machines">{nav}</nav></div></header>
<main class="wrap" id="main">
{body}
</main>
<footer><div class="wrap">
<nav class="cols" aria-label="Every game and demo">{cols}</nav>
<p class="made">Found a bug, or want to tell us what you think? <a href="{FEEDBACK}?subject=Spectrum%20games%20feedback">Email {ADDRESS}</a></p>
<p class="made">All free, and always will be. Made in the UK.</p>
</div></footer>
</body>
</html>
"""


def card(g, lazy=True, machine=False):
    facts = [f'<b>{STATUS[g["status"]]}</b>' if g["kind"] == "game" else "<b>Free</b>"]
    if machine:
        facts.append(MACHINES[g["machine"]]["door"])
    elif g["needs"]:
        facts.append(e(g["needs"]))
    return f"""<a class="card" href="/{g["path"]}">
<div class="pic"><img src="/{g["shot"]}" width="640" height="512" alt="{e(g["alt"])}"{' loading="lazy" decoding="async"' if lazy else ""}></div>
<div class="body"><span class="kind {g["kind"]}">{g["kind"]}</span><h3>{e(g["name"])}</h3><p>{e(g["text"])}</p><p class="facts">{" &middot; ".join(facts)}</p><span class="go">{e(g.get("go", "See the game"))} &rarr;</span></div>
</a>"""


def cards(gs, first=False, machine=False):
    two = " two" if len(gs) in (2, 4) else ""
    return f'<div class="cards{two}">\n' + "\n".join(card(g, not (first and i < 3), machine) for i, g in enumerate(gs)) + "\n</div>"


def items(gs):
    return {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": g["name"], "url": URL + g["path"]} for i, g in enumerate(gs)]}


def home():
    doors = ""
    for k, m in MACHINES.items():
        pics = "".join(f'<img src="/{shot(n)}" width="640" height="512" alt="">' for n in m["mosaic"])
        doors += f"""<a class="door" id="{k}-games" href="/{m["path"]}">
<div class="mosaic">{pics}</div>
<div class="body"><h2>{m["door"]}</h2><p>{m["door_text"]}</p>
<div class="count"><span class="kind game">{count(len(some(k, "game")), "game")}</span><span class="kind demo">{count(len(some(k, "demo")), "demo")}</span></div>
<span class="go">{m["door"]} games and demos &rarr;</span></div>
</a>
"""
    newest = sorted((g for g in ALL if g["status"] != "soon"), key=lambda g: g["added"], reverse=True)[:3]
    body = f"""<div class="intro">
<h1>Which Spectrum are you playing on?</h1>
<p class="lead">Free games and demos for the ZX Spectrum Next and the original 48K and 128K, written from scratch in Z80 assembly. No Spectrum? Both have free emulators for a computer.</p>
</div>
<div class="doors">
{doors}</div>
<section class="list" id="newest"><h2>Newest</h2>
{cards(newest, machine=True)}
</section>"""
    ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "Games for the Spectrum", "url": URL, "inLanguage": "en-GB"}
    return page("", "Free games for the ZX Spectrum Next and classic Spectrum",
                "Free games and demos for the ZX Spectrum Next and the original 48K and 128K Spectrum, written from scratch in Z80 assembly. Pick your machine and play.",
                body, ld, ("share.png", "Titles from the games for the ZX Spectrum Next and the classic Spectrum"))


def section(k):
    m = MACHINES[k]
    other = MACHINES["spectrum" if k == "next" else "next"]
    games, demos = some(k, "game"), some(k, "demo")
    body = f"""<div class="intro">
<h1>{m["h1"]}</h1>
<p class="lead">{m["lead"]}</p>
</div>
<section class="list" id="games" style="padding-top:0"><h2>Games <small>{sum(g["status"] != "soon" for g in games)} to play</small></h2>
{cards(games, first=True)}
</section>
<section class="list" id="demos"><h2>Demos <small>{len(demos)} to watch</small></h2>
<p class="sub">{m["demos"]}</p>
{cards(demos)}
</section>
<section class="how" id="how"><h2>How to play them</h2>
{HOW[k]}
</section>
<p class="other">Got the other one? <a href="/{other["path"]}">Games and demos for the {other["door"]}</a></p>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": m["title"], "description": m["desc"], "url": URL + m["path"], "inLanguage": "en-GB", "mainEntity": items(games + demos)},
        {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Games for the Spectrum", "item": URL}, {"@type": "ListItem", "position": 2, "name": m["door"], "item": URL + m["path"]}]}]}
    return page(m["path"], m["title"], m["desc"], body, ld, (f"share-{k}.png", f"Titles from the games for the {m['door']}"), here=k)


def missing():
    body = """<div class="intro"><h1>Nothing here</h1>
<p class="lead">That page has moved, or never was. Everything is under one of these, or in the list below.</p></div>
<p class="other"><a href="/next/">ZX Spectrum Next</a> &nbsp; <a href="/spectrum/">Classic Spectrum</a></p>"""
    return page("404.html", "Page not found", "That page isn't here.", body, None, ("share.png", ""))


def sitemap():
    """Every page of every site in the catalogue, with the day it last changed."""
    urls = [(URL + p, None) for p in ("", "next/", "spectrum/")]
    for name in sorted({g["path"].split("/")[0] for g in ALL}):
        repo = SITES / f"{name}-site"
        if not repo.is_dir():
            raise SystemExit(f"{repo} is missing: clone it, or its pages drop out of the sitemap")
        git = lambda *a: subprocess.run(["git", "-C", str(repo), *a], capture_output=True, text=True, check=True).stdout.strip()
        for f in sorted(git("ls-files", "*.html").split("\n"), key=lambda f: (f.count("/"), f)):
            if "noindex" not in (repo / f).read_text():
                urls.append((f"{URL}{name}/{re.sub(r'index[.]html$', '', f)}", git("log", "-1", "--format=%as", "--", f)))
    rows = "\n".join(f"<url><loc>{u}</loc>{f'<lastmod>{d}</lastmod>' if d else ''}</url>" for u, d in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{rows}\n</urlset>\n', len(urls)


for k, m in MACHINES.items():
    (HERE / m["path"]).mkdir(exist_ok=True)
    (HERE / m["path"] / "index.html").write_text(section(k))
(HERE / "index.html").write_text(home())
(HERE / "404.html").write_text(missing())
(HERE / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n")
xml, n = sitemap()
(HERE / "sitemap.xml").write_text(xml)
print(f"index.html, next/, spectrum/, 404.html, robots.txt, sitemap.xml ({n} pages)")
