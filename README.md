# LatexTemplates (`bragi`; god of poetry)

`bragi` is the LaTeX writing layer of the [Asgard](https://github.com/AstroKriel/Asgard) ecosystem: an organised header covering common capabilities, ready to copy into any document.

## How to use it

Copy `header/` into a project, then in the main document:

```latex
\usepackage{import}
\subimport{header/}{header}
```

From a file one level deeper (e.g. `notes/`), use `\subimport{../header/}{header}` instead: `\subimport` resolves relative to the file that calls it, so this works at any depth.

`example.tex` is a one-page derivation (splitting the Lorentz force into magnetic pressure and tension) that exercises the vector/tensor macros, section and equation cross-referencing, and labelled/unlabelled `align` blocks; compile it directly (`latexmk -pdf example.tex`) to check the header works.

## Project layout

```
header/
├── header.tex  # single entry point; \subimport-s everything below
├── packages/   # \usepackage lines, one topic per file
└── aliases/    # \newcommand macros, one topic per file
```

## License

This project is licensed under the MIT License; see the [LICENSE](./LICENSE) file for details.
