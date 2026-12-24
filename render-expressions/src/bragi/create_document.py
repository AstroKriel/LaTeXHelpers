## { MODULE

##
## === DEPENDENCIES
##

## stdlib
from collections.abc import Sequence
from pathlib import Path

## local
from bragi import render_settings

##
## === FILE NAMES
## folders are linked into the build folder, so the paths LaTeX reads never hold a folder name with a space or a
## special character.
##

DOCUMENT_NAME = "document"
CONTENT_FILE_NAME = "content.tex"
_HELPERS_FILE_NAME = "modules/helpers.tex"
_NARROW_MATHS_PATH = Path(__file__).resolve().parent / "narrow_display_maths.tex"
_TEMPLATES_LINK_NAME = "bragi-templates"
_TOOL_LINK_NAME = "bragi-tool"


def get_module_link_name(
    module_index: int,
) -> str:
    """Return the name, in the build folder, of the link to the folder of a module."""
    return f"module-{module_index + 1}"


##
## === DOCUMENT
##

## the font size of `standalone` when none is asked for
_LATEX_FONT_SIZE = 10
## keeps strokes that reach past the box of the content inside the image
_BORDER_POINTS = 2


def check_has_content(
    content_text: str,
) -> bool:
    """`True` iff any line holds more than white space or a comment."""
    lines = [_line.strip() for _line in content_text.splitlines()]
    return any((_line != "") and (not _line.startswith("%")) for _line in lines)


def _create_load_line(
    *,
    link_name: str,
    file_path: Path,
) -> str:
    return rf"\subimport{{{link_name}/}}{{{file_path.name}}}"


def create_document_text(
    settings: render_settings.RenderSettings,
) -> str:
    """
    Return a LaTeX document whose one page is the content, cropped to its size.

    The packages bragi needs for itself come after the modules and without options, so they keep the options a
    module gave them. The content goes through a box, since code listings cannot be the argument of a command.
    """
    text_scale = settings.text_style.font_size / _LATEX_FONT_SIZE
    module_lines = [
        _create_load_line(
            link_name=get_module_link_name(_module_index),
            file_path=_module_path,
        ) for _module_index, _module_path in enumerate(settings.module_paths)
    ]
    document_lines = [
        rf"\documentclass[border={_BORDER_POINTS}pt]{{standalone}}",
        r"\usepackage{import}",
        rf"\subimport{{{_TEMPLATES_LINK_NAME}/}}{{{_HELPERS_FILE_NAME}}}",
        *module_lines,
        r"\usepackage{graphicx}",
        r"\usepackage{xcolor}",
        _create_load_line(
            link_name=_TOOL_LINK_NAME,
            file_path=_NARROW_MATHS_PATH,
        ),
        r"\newsavebox{\bragiBox}",
        r"\begin{document}",
        rf"\color[HTML]{{{settings.text_style.colour}}}%",
        r"\begin{lrbox}{\bragiBox}%",
        rf"\input{{{CONTENT_FILE_NAME}}}\unskip",
        r"\end{lrbox}%",
        rf"\scalebox{{{text_scale:.4f}}}{{\usebox{{\bragiBox}}}}%",
        r"\end{document}",
    ]
    return "\n".join(document_lines) + "\n"


def _link_folders(
    *,
    build_dir: Path,
    templates_dir: Path,
    module_paths: Sequence[Path],
) -> None:
    linked_dirs = {
        _TEMPLATES_LINK_NAME: templates_dir,
        _TOOL_LINK_NAME: _NARROW_MATHS_PATH.parent,
    }
    for module_index, module_path in enumerate(module_paths):
        linked_dirs[get_module_link_name(module_index)] = module_path.parent
    for link_name, linked_dir in linked_dirs.items():
        (build_dir / link_name).symlink_to(linked_dir, target_is_directory=True)


def save_document(
    *,
    build_dir: Path,
    templates_dir: Path,
    content_text: str,
    settings: render_settings.RenderSettings,
) -> None:
    """Write everything LaTeX needs to compile the content into `build_dir`."""
    _link_folders(
        build_dir=build_dir,
        templates_dir=templates_dir,
        module_paths=settings.module_paths,
    )
    (build_dir / CONTENT_FILE_NAME).write_text(
        content_text,
        encoding="utf-8",
    )
    (build_dir / f"{DOCUMENT_NAME}.tex").write_text(
        create_document_text(settings),
        encoding="utf-8",
    )


## } MODULE
