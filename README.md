# Games for the ZX Spectrum

The hub at https://mikeynma.github.io/: a front page with two doors, the ZX Spectrum Next (`/next/`) and the classic Spectrum (`/spectrum/`), each listing its games and then its demos (the owner's choice, 2026-12-21). Every game and demo has its own page in its own repo; the hub only links to them.

**Never edit the `.html` files, `robots.txt` or `sitemap.xml`: `build.py` writes them.**

## Adding or changing a card

1. Edit `catalogue.json`. Each entry has `name`, `path` (its page, under the hub), `machine` (`next` or `spectrum`), `kind` (`game` or `demo`), `status` (`out`, `test` for a free test build, `soon`), `added` (the date it went up: the three latest show on the front page), `needs` (the machine or memory), `shot` (a picture in its own site, 5:4 if possible, with the game's name in it), `alt` (what the picture shows), `text` (two sentences) and maybe `go` (the link's words). Cards show in the file's order.
2. `python3 build.py` writes the pages, the 404 page, `robots.txt` and `sitemap.xml` (every page of every site, dated from the `*-site` checkouts beside this one, so pull those first).
3. `python3 share.py` if the pictures on a share card changed (the games on each are listed at its top); look at the result.
4. Commit and push `main`: GitHub publishes it.

Run `build.py` as well after publishing a game's page with new pages in it, so the sitemap has them.

## The rest

- `hub.css`: the look of every page here. The page's words (the doors, "How to play them", titles and descriptions for search) are in `build.py`.
- The classic Spectrum's sites are generated in the ZX Spectrum repository's `sitegen/`; the Next's in each game's `site/`.
- `icon.py` draws `favicon-32.png` and `apple-touch-icon.png`, a pixel joystick.
- `privacy.html` is the laptop backup app's policy, not a game's: keep it where it is.
