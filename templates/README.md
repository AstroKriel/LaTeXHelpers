# Templates

An organised LaTeX header covering common capabilities, ready to copy into any document. It is plain LaTeX, and needs nothing else from this repo.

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
└── header/
    ├── header.tex  # single entry point; \subimport-s everything below
    ├── packages/  # \usepackage lines, one topic per file
    └── aliases/  # \newcommand macros, one topic per file
```
