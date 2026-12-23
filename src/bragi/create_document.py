## { MODULE

##
## === DEPENDENCIES
##

## stdlib
from pathlib import Path

## local
from bragi import image_settings

##
## === FILE NAMES
## the header is linked into the build folder, so the path LaTeX reads never holds a space or a special character.
##

DOCUMENT_NAME = "document"
EXPRESSION_FILE_NAME = "expression.tex"
_HEADER_LINK_NAME = "header"

##
## === DOCUMENT
##

## the font size of `standalone` when none is asked for
_LATEX_FONT_SIZE = 10
## keeps strokes that reach past the box of the expression inside the image
_BORDER_POINTS = 2


def fill_blank_lines(
    expression_text: str,
) -> str:
    """
    Return the expression with a `%` on each blank line, since a blank line inside maths is a LaTeX error.

    The lines are kept, so the line numbers of LaTeX errors match the source file.
    """
    filled_lines: list[str] = []
    for line in expression_text.splitlines():
        line_is_blank = line.strip() == ""
        if line_is_blank:
            filled_lines.append("%")
        else:
            filled_lines.append(line)
    return "\n".join(filled_lines) + "\n"


def check_has_maths(
    expression_text: str,
) -> bool:
    """`True` iff any line holds more than white space or a comment."""
    lines = [_line.strip() for _line in expression_text.splitlines()]
    return any((_line != "") and (not _line.startswith("%")) for _line in lines)


def create_document_text(
    text_style: image_settings.TextStyle,
) -> str:
    """Return a LaTeX document whose one page is the expression, cropped to its size."""
    text_scale = text_style.font_size / _LATEX_FONT_SIZE
    document_lines = [
        rf"\documentclass[border={_BORDER_POINTS}pt]{{standalone}}",
        r"\usepackage{import}",
        rf"\subimport{{{_HEADER_LINK_NAME}/}}{{header}}",
        r"\begin{document}",
        rf"\color[HTML]{{{text_style.colour}}}%",
        rf"\scalebox{{{text_scale:.4f}}}{{$\begin{{aligned}}",
        rf"\input{{{EXPRESSION_FILE_NAME}}}",
        r"\end{aligned}$}%",
        r"\end{document}",
    ]
    return "\n".join(document_lines) + "\n"


def save_document(
    *,
    build_dir: Path,
    header_dir: Path,
    expression_text: str,
    text_style: image_settings.TextStyle,
) -> None:
    """Write everything LaTeX needs to compile the expression into `build_dir`."""
    (build_dir / _HEADER_LINK_NAME).symlink_to(header_dir, target_is_directory=True)
    (build_dir / EXPRESSION_FILE_NAME).write_text(
        fill_blank_lines(expression_text),
        encoding="utf-8",
    )
    (build_dir / f"{DOCUMENT_NAME}.tex").write_text(
        create_document_text(text_style),
        encoding="utf-8",
    )


## } MODULE
