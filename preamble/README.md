# Preamble

What goes before `\begin{document}`: LaTeX packages, macros, fonts, and journal styles, grouped so that changing journal changes one folder. A starting document for each journal shows how they are used. It is plain LaTeX, and needs nothing else from this repo.

```text
preamble/
├── core.tex  # the list of modules every paper loads
├── modules/  # packages and macros, one purpose per file; the same for every journal
├── journals/  # one folder per journal: starting document, settings, class, and bibliography style
│   └── mnras/, open-journal/, prl/, thesis/
├── header.tex  # what one paper loads: core, and what it needs besides
├── paper.tex  # what belongs to one paper only, such as citation shortcuts
└── example.tex  # one-page derivation that exercises the modules
```

The files of `modules/` are also what [`bragi render`](../render-expressions/README.md) loads, so a macro added there works in papers and in renders.

## Start a paper

From this folder, copy the shared files and one journal into the project, and move the starting document to its root, e.g. for PRL:

```bash
mkdir -p <paper>/header
cp -r modules core.tex header.tex paper.tex <paper>/header/
cp -r journals/prl <paper>/header/journal
mv <paper>/header/journal/main.tex <paper>/main.tex
```

Put the bibliography in `<paper>/header/refs.bib`. A thesis also needs `journals/mnras/mnras.bst` in `header/journal/`.

- To name what the paper needs besides core, edit `header.tex`. Leave out what it does not use, since a package can clash with a journal class.
- To change a macro for one paper, use `\renewcommand` in `paper.tex`.
- To change journal, replace `header/journal/`, and the class, title block, and bibliography style in `main.tex`; the `main.tex` of the new journal shows them.

From a file one level deeper (e.g. `notes/`), load the header with `\subimport{../header/}{header}`: `\subimport` resolves relative to the file that calls it, so this works at any depth.

## Modules

Core:

| File | Holds |
|---|---|
| `helpers.tex` | commands the other files use; always first |
| `colour.tex` | colours, with extra names such as `RoyalBlue` |
| `figures.tex` | image files |
| `math.tex` | maths packages; brackets, vectors, and derivatives |
| `text.tex` | lists, boxes, and shorthand such as `\ie` and `\eg` |
| `citations.tex` | `natbib` |

Named by each paper:

| File | Holds |
|---|---|
| `fonts/` | `computer-modern.tex` or `latin-modern.tex` |
| `symbols.tex` | physics symbols, such as `\mSonicMach` |
| `units.tex` | units, such as `\ukpc` |
| `drafting.tex` | `\TODO` and highlighting; remove it before submitting, and LaTeX stops at any that is left |
| `floats.tex` | captions, subfigures, and placement |
| `tables.tex`, `diagrams.tex`, `graphs.tex`, `code.tex` | tables, TikZ diagrams, `pgfplots` graphs, and code listings |
| `links.tex` | `hyperref` and `cleveref`; after every other module |

## Journals

| Folder | Notes |
|---|---|
| `mnras/` | class version 3.3 |
| `open-journal/` | cannot load `floats.tex`; the class has one change from the official file, the spacing below the title |
| `prl/` | the class and bibliography style come with TeX Live |
| `thesis/` | page layout and headings of a thesis |

To add a journal, add a folder with a `main.tex` and a `style.tex`, and its class and bibliography style if TeX Live does not have them.

To check the modules, compile the example with `latexmk -pdf example.tex`.
