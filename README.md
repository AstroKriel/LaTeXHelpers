# LatexTemplates (`bragi`; god of poetry)

`bragi` is the LaTeX writing layer of the [Asgard](https://github.com/AstroKriel/Asgard) ecosystem: one set of packages and macros, used both to write papers and to draw expressions for slides, so the same source looks the same in both.

| Folder | What it holds |
|---|---|
| [`preamble/`](preamble/README.md) | plain LaTeX: packages, macros, and fonts by purpose, with a style and a starting document for each journal |
| [`render-expressions/`](render-expressions/README.md) | a Python project: the `bragi render` command, which turns an equation, diagram, graph, table, or code listing into an SVG, PDF, or PNG |

`render-expressions/` loads its modules from `preamble/`, so a macro added there works in papers and in renders. `preamble/` never depends on `render-expressions/`, so it can be used on its own.

## Write a paper

There is a starting document for MNRAS, the Open Journal of Astrophysics, Physical Review Letters, and a thesis. Copy the shared files and one journal into the project; the commands are in [Start a paper](preamble/README.md#start-a-paper). The paper then keeps its own copy, and needs nothing from this repo to compile.

## Render an expression

Install the command from a clone, as in [Getting set up](render-expressions/README.md#getting-set-up). Then list the modules to load in a `bragi.toml` next to the files to render:

```toml
modules = ["@preamble/modules/math.tex"]
```

and render one of them:

```bash
bragi render energy.tex
```

This writes `energy.svg` next to `energy.tex`, with a transparent background.

## License

This project is licensed under the MIT License; see the [LICENSE](./LICENSE) file for details.
