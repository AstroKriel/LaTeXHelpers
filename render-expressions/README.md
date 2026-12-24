# Render expressions

Slide software changes the fonts of expressions between machines, and supports only part of LaTeX. `bragi render` draws an equation, diagram, graph, table, or code listing once, with every glyph stored as an outline in the SVG, so the image looks the same on a machine without LaTeX or its fonts.

## Getting set up

> **Note:** tested only on Linux (Ubuntu), with LibreOffice Impress. The Arch and macOS steps below, and placing an image in Keynote, are not tested yet.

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

`--editable` is required: the command then runs from the clone and reads `preamble/` there, so a fixed macro is used by the next render. Keep the clone; after moving it, install again.

## Usage

Put a `bragi.toml` next to the files to render, and list the modules to load:

```toml
modules = [
    "@preamble/modules/colour.tex",
    "@preamble/modules/math.tex",
]
```

Write each file as in the body of a paper, without `\documentclass` or `\begin{document}`, e.g. `energy.tex`:

```latex
\begin{align}
    \mppFrac{}{t} \rfrac{b^2}{8\pi}
        + \mDiv{\mVector{s}}
        &= -\mVector{u} \cdot \rbrac{\mVector{j} \times \mVector{b}}
\end{align}
```

Then render it, which writes `energy.svg` next to it and replaces the image of an earlier render:

```bash
bragi render energy.tex
```

`--format` selects `svg`, `pdf`, or `png`; the default is `svg`. The background is always transparent.

> **Note:** use SVG in LibreOffice Impress; it draws a white box behind a PDF.

## Modules

The list is exactly what is loaded, in that order. Each entry is the path of a `.tex` file:

| Path starts with | Relative to |
|---|---|
| `@preamble/` | `preamble/` in the clone of this repo |
| `./` or `../` | the folder of `bragi.toml` |

The modules in `preamble/modules/`, e.g. `@preamble/modules/math.tex`:

| Module | For |
|---|---|
| `colour.tex` | colours, with extra names such as `RoyalBlue`; list it before `diagrams.tex`, `graphs.tex`, `code.tex`, `text.tex`, and `drafting.tex` |
| `math.tex` | maths, with macros for brackets, vectors, and derivatives |
| `symbols.tex` | physics symbols, such as the Mach number; list it after `math.tex` |
| `units.tex` | units |
| `diagrams.tex` | TikZ diagrams |
| `graphs.tex` | graphs with `pgfplots`, drawn from formulas or from data files next to the source |
| `tables.tex` | tables |
| `code.tex` | code with `listings` |
| `text.tex` | lists and boxes |
| `drafting.tex` | highlighting |
| `fonts/latin-modern.tex` | Latin Modern, in place of Computer Modern; list it before `math.tex` |

A module that needs a package nothing before it loads stops the render, and names a module to list before it.

### Use your own modules

Write an ordinary `.tex` file and list its path:

```toml
modules = [
    "@preamble/modules/math.tex",
    "./my-macros.tex",
]
```

- To use your own version of a shared module, list your file in its place.
- To change a macro of a module listed earlier, use `\renewcommand`. `\newcommand` stops with an error, and `\providecommand` keeps the earlier macro without a message.
- To change the font, list a module that loads one, e.g. a file of your own that holds `\usepackage{newtxtext,newtxmath}`.

The tool also loads a few things for itself, and prints them with the list: `import` and the helper commands of `preamble/` before the modules, and `graphicx`, `xcolor`, and its own `narrow_display_maths.tex` after them.

## Text size and colour

Both are set in `bragi.toml`, for every file in the folder:

```toml
colour = "FFFFFF"
font-size = 32
```

| Setting | Meaning | Default |
|---|---|---|
| `colour` | text colour as six hex digits | `"000000"` |
| `font-size` | text size in points; the rest of the image scales with it | `24` |

For one part of an expression, use `\textcolor`. Images rendered at the same font size have matching text when they are placed at their original size.

## Limits

- Equation numbers and labels are left out, and `\tag` is an error.
- A whole `figure` or `table` environment, with its caption, is an error; render what is inside it.
- Text is one line; put a longer text in a `minipage`.
