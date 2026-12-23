# Templates

An organised LaTeX header covering common capabilities, ready to copy into any document. It is plain LaTeX, and needs nothing else from this repo.

The same packages and macros are also grouped by topic into modules, e.g. `math.tex`, for the [`bragi render`](../render-expressions/README.md) command. The modules load the files of `header/`, so a macro added there works in papers and in renders.

## Use the header

Copy `templates/header/` into a project, then in the main document:

```latex
\usepackage{import}
\subimport{header/}{header}
```

From a file one level deeper (e.g. `notes/`), use `\subimport{../header/}{header}` instead: `\subimport` resolves relative to the file that calls it, so this works at any depth.

`example.tex` is a one-page derivation (splitting the Lorentz force into magnetic pressure and tension) that exercises the vector/tensor macros, section and equation cross-referencing, and labelled/unlabelled `align` blocks; compile it directly (`latexmk -pdf example.tex`) to check the header works.

## Layout

```text
templates/
├── example.tex  # one-page derivation that exercises the header
├── colour.tex, math.tex, diagrams.tex, graphs.tex, tables.tex, code.tex  # modules for `bragi render`
└── header/
    ├── header.tex  # single entry point; \subimport-s everything below
    ├── helpers.tex  # commands the other files use
    ├── packages/  # \usepackage lines, one topic per file
    └── aliases/  # \newcommand macros, one topic per file
```
