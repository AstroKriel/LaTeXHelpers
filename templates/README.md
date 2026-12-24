# Templates

LaTeX packages and macros for papers, grouped so that changing journal changes one folder. It is plain LaTeX, and needs nothing else from this repo.

```text
templates/
├── topics/  # packages and macros, one topic per file; the same for every journal
├── journals/  # one folder per journal: its settings, class, and bibliography style
│   └── mnras/, open-journal/, prl/, thesis/
├── header.tex  # the list of files a paper loads, in order
├── paper.tex  # what belongs to one paper only, such as citation shortcuts
└── example.tex  # one-page derivation that exercises the topics
```

The files of `topics/` are also the modules of [`bragi render`](../render-expressions/README.md), so a macro added there works in papers and in renders.

## Start a paper

From this folder, copy the topics, the two files, and one journal into the project, e.g. for PRL:

```bash
mkdir <paper>/header
cp -r topics header.tex paper.tex <paper>/header/
cp -r journals/prl <paper>/header/journal
```

Then load the header in the main document. The class and bibliography style of each journal are at the top of its `style.tex`:

```latex
\documentclass[aps,prl,reprint,superscriptaddress,amsmath,amssymb]{revtex4-2}
\usepackage{import}
\subimport{header/}{header}
```

From a file one level deeper (e.g. `notes/`), use `\subimport{../header/}{header}` instead: `\subimport` resolves relative to the file that calls it, so this works at any depth.

- To load more or fewer topics, edit the list in `header.tex`; leave out what the paper does not use, since a package can clash with a journal class.
- To change a macro for one paper, use `\renewcommand` in `paper.tex`.
- To change journal, replace `header/journal/`, and the class, title block, and bibliography style in the main document.

A thesis also needs `journals/mnras/mnras.bst` in `header/journal/`.

## Topics

| File | Holds |
|---|---|
| `helpers.tex` | commands the other files use; always first |
| `fonts.tex` | font encoding |
| `colour.tex` | colours, with extra names such as `RoyalBlue` |
| `figures.tex` | image files |
| `math.tex` | maths packages; brackets, vectors, and derivatives |
| `physics.tex` | dimensionless numbers and units |
| `text.tex` | highlighting, lists, boxes, `\ie` and `\eg`, and `\TODO` |
| `floats.tex` | captions, subfigures, and placement |
| `tables.tex`, `diagrams.tex`, `graphs.tex`, `code.tex` | tables, TikZ diagrams, `pgfplots` graphs, and code listings |
| `citations.tex` | `natbib` |
| `links.tex` | `hyperref` and `cleveref`; after every other topic |

## Journals

| Folder | Notes |
|---|---|
| `mnras/` | class version 3.3 |
| `open-journal/` | cannot load `floats.tex`; the class has one change from the official file, the spacing below the title |
| `prl/` | the class and bibliography style come with TeX Live |
| `thesis/` | page layout and headings of a thesis |

To add a journal, add a folder with a `style.tex`, and its class and bibliography style if TeX Live does not have them.

To check the topics, compile the example with `latexmk -pdf example.tex`.
