# Render expressions

Slide software changes the fonts of expressions between machines, and supports only part of LaTeX. `bragi render` draws the expression once, using the macros in `templates/header/`, with every glyph stored as an outline in the SVG, so the image looks the same on a machine without LaTeX or its fonts.

## Getting set up

The command needs a LaTeX installation and `pdftocairo`, which comes with poppler. On Arch:

```bash
sudo pacman -S texlive poppler
```

On macOS, with Homebrew:

```bash
brew install --cask mactex-no-gui
brew install poppler
```

Then install the command from a clone of this repo:

```bash
git clone https://github.com/AstroKriel/LatexTemplates.git
cd LatexTemplates/render-expressions
uv tool install --editable .
```

With `--editable`, the command reads `templates/header/` from the clone, so a new macro works in the next render without reinstalling.

## Usage

Write only the maths into a `.tex` file, e.g. `energy.tex`, without `$` or an `align` environment. For several lines, use `&` and `\\` as in `align`:

```latex
\mppFrac{}{t} \rfrac{b^2}{8\pi}
    + \mDiv{\mVector{s}}
    = -\mVector{u} \cdot \rbrac{\mVector{j} \times \mVector{b}}
```

Then render it, which writes `energy.svg` next to it and replaces the image of an earlier render:

```bash
bragi render energy.tex
```

| Option | Sets | Default |
|---|---|---|
| `--format` | `svg`, `pdf`, or `png` | `svg` |
| `--font-size` | text size in points | `24` |
| `--colour` | text colour as six hex digits, e.g. `FFFFFF` for white | `000000` |

The background is always transparent. Images rendered at the same font size have matching text when they are placed at their original size.

> **Note:** use SVG in LibreOffice Impress; it draws a white box behind a PDF.
