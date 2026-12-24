# LatexTemplates (`bragi`; god of poetry)

`bragi` is the LaTeX writing layer of the [Asgard](https://github.com/AstroKriel/Asgard) ecosystem. Each folder is one way it helps, with its own README:

| Folder | What it does |
|---|---|
| [`templates/`](templates/README.md) | packages and macros by purpose, and a starting document for each journal, ready to copy into any paper |
| [`render-expressions/`](render-expressions/README.md) | the `bragi render` command, which turns an equation, diagram, graph, table, or code listing into an image for slides |

`render-expressions/` uses the modules in `templates/`; `templates/` never depends on `render-expressions/`, so it can be used on its own.

## License

This project is licensed under the MIT License; see the [LICENSE](./LICENSE) file for details.
