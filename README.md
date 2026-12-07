<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/lemchenet-lockup-dark.svg">
    <img src="assets/lemchenet-lockup.svg" alt="Lemche.NET" height="64">
  </picture>
</p>

# Lemche.NET brand

The logo, colours, and type behind [lemche.net](https://lemche.net), [products.lemche.net](https://products.lemche.net), and the [LemcheNET](https://github.com/LemcheNET) organisation. Everything in `assets/` is generated; change the source and rebuild.

## The mark

<img src="assets/lemchenet-mark.svg" alt="" width="96" align="right">

A route starts outside, in amber, and comes in through the one opening to the core. The amber is the customer. The white frame is the organisation, and the white square is what it actually does.

It is the site's headline, *Scaling from the outside in*, drawn as a picture: start where the customer is, and have one deliberate way in rather than a row of gates.

The tile and its indigo gradient are shared with the product icons, so the family reads as one.

## Files

| File | Use it for |
| :-- | :-- |
| `assets/lemchenet-mark.svg` | The mark on its tile. Default choice |
| `assets/lemchenet-mark-mono.svg` | One colour, no tile. Takes `currentColor`, for print and UI chrome |
| `assets/lemchenet-lockup.svg` | Mark and wordmark on light backgrounds |
| `assets/lemchenet-lockup-dark.svg` | Mark and wordmark on dark backgrounds |
| `assets/favicon.svg`, `assets/favicon.ico` | Browser tabs (the `.ico` holds 16, 32, and 48 px) |
| `assets/lemchenet-180.png` | Apple touch icon |
| `assets/lemchenet-192.png`, `assets/lemchenet-512.png` | Web app icons, avatars, social previews |
| `tokens/tokens.json`, `tokens/tokens.css` | Colours and fonts for pages |
| `assets/wallpapers/` | Video-call backgrounds (Teams and similar), see below |

For a website, the usual set is:

```html
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="favicon.svg">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
```

## Colour

| Token | Light | Dark | Role |
| :-- | :-- | :-- | :-- |
| Tile | `#3d5bd9` → `#2a2f8f` | same | Mark background, product icon tiles |
| Customer | `#ffc247` | same | The amber route. Use it for one thing per picture, never as decoration |
| Accent | `#3b6fd8` | `#7aa2f7` | Links, `.NET` in the wordmark |
| Ink | `#1c1d1f` | `#ececec` | Text |
| Muted | `#5d6066` | `#a2a5ab` | Secondary text |
| Background | `#f7f7f5` | `#16171a` | Page |
| Card / line | `#ffffff` / `#e3e3df` | `#1f2024` / `#2d2f34` | Surfaces and borders |

## Video-call backgrounds

Five backgrounds in `assets/wallpapers/`, each as SVG and as PNG at 1920×1080 and 3840×2160. In Teams, upload the 1920×1080 PNG under **Background effects → Add new**.

| File stem | Look | Use it for |
| :-- | :-- | :-- |
| `lemchenet-background-dark` | Dark page, indigo glow, large faint mark | Default |
| `lemchenet-background-tile` | Full tile gradient, large faint mark | Strongest brand colour; the lockup has the least contrast here |
| `lemchenet-background-light` | Light page, faint grid, large faint mark | Daylight rooms, formal meetings |
| `lemchenet-background-blueprint` | Dark grid, amber route only | Minimal |
| `lemchenet-background-neutral` | Dark grid, faint one-colour mark, no wordmark or tagline | Meetings where the brand should stay in the background |

The centre stays empty for the person. The lockup and tagline sit top left, clear of the name badge Teams draws bottom left. The mark sits in the right third, beside the shoulder rather than behind the head. Your own preview is mirrored; others see the text the right way round.

## Type

- **Wordmark:** IBM Plex Sans, Bold for "Lemche" and Medium for ".NET". The lockup files have the text converted to outlines, so they do not depend on installed fonts. IBM Plex is under the SIL Open Font License.
- **Pages:** the system UI font stack in `tokens.css`. No web fonts to download.

## Name

Write **Lemche.NET** in text. **LemcheNET** is only the GitHub organisation name, because GitHub does not allow the dot.

## Use

- Keep clear space around the mark of at least a quarter of its width.
- Smallest size is 16 px. It is tested there, and the amber route still reads.
- Do not recolour the tile, rotate the mark, or move the amber outside the route.
- In one colour the mark resembles a generic "sign in" icon. Prefer the colour version wherever colour is available.

## Rebuild

Needs Python with fontTools, Google Chrome (headless, for the PNGs), and ImageMagick (for the `.ico`).

```bash
python3 -I tools/build.py
python3 -I tools/wallpapers.py
```

`wallpapers.py` reads the lockups that `build.py` writes, so run it second.

## Why this mark

`archive/concepts/` keeps the rejected designs, so the reasoning is not lost:

- **Guardrail** (an L inside a rail): clean, but generic, and says nothing about the customer.
- **Perimeter** (a boundary with one exit): fits a security story, but it is inside-out, about what leaves rather than who arrives.
- **One path** (L and N as one line): read as "IN".
- **Outside-in, first version:** the right idea, but the round core looked like a power plug.
- **Corner entry and Route:** in one colour, both looked like the standard "open in new window" icon, which means the opposite.

## Licence

© Valdemar Lemche. All rights reserved for the Lemche.NET name and mark. You may use the files unchanged to refer to Lemche.NET or its projects, for example in an article or a list of tools. The tokens and the build script are MIT-licensed; see [LICENSE](LICENSE).
