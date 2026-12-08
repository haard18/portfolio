# The desk (index.html generator)

`index.html` is generated. Edit these files instead, then run `npm run desk`.

| File | What it is |
| --- | --- |
| `build_desk.py` | All content: the objects on the desk (position, size, tilt, image, label), drawer groups, wins, the "me" card. |
| `desk_template.html` | Layout, styles and behaviour. `{{OBJECTS}}`, `{{DRAWER}}` and `{{DATA}}` are filled in by the build. |
| `prep.py` | Turns a generated illustration on a white background into a transparent WebP: `python3 scripts/desk/prep.py in.png public/desk/name.webp 560` (400 for drawer-only items). |
| `art_style.txt` | The style prompt every illustration was generated with. Keep using it, with `public/desk/turntable.webp` as the reference image, so new objects match. |

Adding an object: generate it in the art style, run `prep.py`, add an entry to `ITEMS` in `build_desk.py` (`desk=True` to put it on the desk, otherwise it only appears in the drawer), run `npm run desk`.

Music: `public/desk/lofi.mp3` is "Chill lofi inspired" by omfgdude, CC0 (https://opengameart.org/content/chill-lofi-inspired). Swap it only for a track you have the rights to host.
