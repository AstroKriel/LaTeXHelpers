## { MODULE

##
## === DEPENDENCIES
##

## stdlib
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

## personal
from huginn import manage_log, manage_shell

## local
from bragi import (
    create_document,
    extract_latex_error,
    image_settings,
    project_paths,
    render_settings,
    save_image,
)

##
## === SETTINGS
##

_PNG_DOTS_PER_INCH = 600
## stops content that sends TeX into an endless loop
_LATEX_TIMEOUT_SECONDS = 120
## keeps each message of the LaTeX log on one line
_MAX_LATEX_LOG_LINE_CHARS = 1000

##
## === CHECKS
##


def _ensure_programs_are_installed(
    image_format: image_settings.ImageFormat,
) -> None:
    program_sources = {"pdflatex": "a LaTeX installation"}
    if image_format is not image_settings.ImageFormat.PDF:
        program_sources["pdftocairo"] = "poppler"
    for program_name, program_source in program_sources.items():
        program_path = shutil.which(program_name)
        if program_path is None:
            manage_log.exit_with_error(f"`{program_name}` not found; it comes with {program_source}, see the README.")


def _read_content(
    source_path: Path,
) -> str:
    path_is_tex_file = (source_path.suffix == ".tex") and source_path.is_file()
    if not path_is_tex_file:
        manage_log.exit_with_error(f"the file to render must be an existing `.tex` file; got {source_path}.")
    content_text = source_path.read_text(encoding="utf-8")
    content_is_given = create_document.check_has_content(content_text)
    if not content_is_given:
        manage_log.exit_with_error(f"there is nothing to render in {source_path}.")
    return content_text


def _get_templates_dir() -> Path:
    try:
        return project_paths.get_templates_dir()
    except FileNotFoundError as error:
        manage_log.exit_with_error(str(error))


def _load_settings(
    *,
    settings_path: Path,
    templates_dir: Path,
) -> render_settings.RenderSettings:
    if not settings_path.is_file():
        example_line = 'modules = ["@templates/modules/math.tex"]'
        manage_log.exit_with_error(
            f"no {settings_path}; create it and list the modules to load, e.g.\n{example_line}",
        )
    try:
        return render_settings.load_render_settings(
            settings_path,
            templates_dir=templates_dir,
        )
    except ValueError as error:
        manage_log.exit_with_error(f"{settings_path}: {error}")


##
## === BUILDING
##


def _name_source_files(
    latex_error: str,
    *,
    source_path: Path,
    module_paths: tuple[Path, ...],
) -> str:
    """Return a LaTeX error with the names used in the build folder replaced by the files they stand for."""
    named_error = latex_error.replace(f"./{create_document.CONTENT_FILE_NAME}", str(source_path))
    for module_index, module_path in enumerate(module_paths):
        link_name = create_document.get_module_link_name(module_index)
        named_error = named_error.replace(f"./{link_name}/", f"{module_path.parent}/")
    return named_error


def _exit_with_latex_error(
    *,
    build_dir: Path,
    source_path: Path,
    module_paths: tuple[Path, ...],
) -> None:
    log_path = build_dir / f"{create_document.DOCUMENT_NAME}.log"
    if log_path.is_file():
        log_text = log_path.read_text(
            encoding="utf-8",
            errors="replace",
        )
        latex_error = extract_latex_error.extract_latex_error(log_text)
    else:
        latex_error = None
    if latex_error is None:
        manage_log.exit_with_error("LaTeX failed without saying why.")
    else:
        named_error = _name_source_files(
            latex_error,
            source_path=source_path,
            module_paths=module_paths,
        )
        manage_log.exit_with_error(f"LaTeX could not compile {source_path}.\n{named_error}")


def _get_latex_search_path(
    source_dir: Path,
) -> str:
    """
    Return the folders LaTeX looks in: the ones it already uses, then the folder of the source.

    The source folder is there for files the content reads, e.g. the data of a graph. It comes last, so a file in it
    never replaces one that belongs to a LaTeX package.
    """
    ## an empty entry stands for the default folders of LaTeX
    current_search_path = os.environ.get("TEXINPUTS", "")
    return f"{current_search_path}:{source_dir}"


def _compile_document(
    *,
    build_dir: Path,
    source_path: Path,
    module_paths: tuple[Path, ...],
) -> None:
    latex_search_path = _get_latex_search_path(source_path.resolve().parent)
    try:
        manage_shell.run_cmd_and_capture_output(
            cmd_parts=[
                (
                    "env",
                    f"TEXINPUTS={latex_search_path}",
                    f"max_print_line={_MAX_LATEX_LOG_LINE_CHARS}",
                ),
                "pdflatex",
                "-interaction=nonstopmode",
                "-halt-on-error",
                "-file-line-error",
                "-no-shell-escape",
                f"{create_document.DOCUMENT_NAME}.tex",
            ],
            working_directory=build_dir,
            timeout_seconds=_LATEX_TIMEOUT_SECONDS,
        )
    except subprocess.CalledProcessError:
        _exit_with_latex_error(
            build_dir=build_dir,
            source_path=source_path,
            module_paths=module_paths,
        )
    except subprocess.TimeoutExpired:
        manage_log.exit_with_error(f"LaTeX was still running after {_LATEX_TIMEOUT_SECONDS} s, so it was stopped.")


def _convert_document(
    *,
    build_dir: Path,
    image_format: image_settings.ImageFormat,
) -> Path:
    """Convert the compiled PDF to the image format, and return the path of the result in `build_dir`."""
    document_name = create_document.DOCUMENT_NAME
    pdf_name = f"{document_name}.pdf"
    if image_format is image_settings.ImageFormat.SVG:
        manage_shell.run_cmd_and_show_output(
            cmd_parts=["pdftocairo", "-svg", pdf_name, f"{document_name}.svg"],
            working_directory=build_dir,
        )
    elif image_format is image_settings.ImageFormat.PNG:
        ## `pdftocairo` adds the `.png` itself
        manage_shell.run_cmd_and_show_output(
            cmd_parts=[
                "pdftocairo",
                "-png",
                "-singlefile",
                "-transp",
                "-r",
                str(_PNG_DOTS_PER_INCH),
                pdf_name,
                document_name,
            ],
            working_directory=build_dir,
        )
    return build_dir / f"{document_name}.{image_format.value}"


##
## === COMMAND
##


def _report_modules(
    settings: render_settings.RenderSettings,
) -> None:
    module_items = {
        f"module {_module_index + 1}": _module_path
        for _module_index, _module_path in enumerate(settings.module_paths)
    }
    manage_log.log_note(
        "modules to load, in order",
        items={
            **module_items,
            "bragi itself": "import and helpers.tex before them; graphicx, xcolor, and narrow_display_maths.tex after",
        },
    )


def render(
    *,
    source_path: Path,
    format: image_settings.ImageFormat,
) -> None:
    """Render a `.tex` file into an image next to it, with the modules listed in the `bragi.toml` beside it."""
    manage_log.log_task(f"rendering {source_path}")
    content_text = _read_content(source_path)
    templates_dir = _get_templates_dir()
    settings = _load_settings(
        settings_path=source_path.parent / render_settings.SETTINGS_FILE_NAME,
        templates_dir=templates_dir,
    )
    _ensure_programs_are_installed(format)
    _report_modules(settings)
    image_path = source_path.with_suffix(f".{format.value}")
    with tempfile.TemporaryDirectory(prefix="bragi_") as build_dir_text:
        build_dir = Path(build_dir_text)
        manage_shell.run_fn(
            fn=create_document.save_document,
            purpose="wrap the content in a LaTeX document",
            fn_kwargs={
                "build_dir": build_dir,
                "templates_dir": templates_dir,
                "content_text": content_text,
                "settings": settings,
            },
            items={"folder": build_dir},
        )
        _compile_document(
            build_dir=build_dir,
            source_path=source_path,
            module_paths=settings.module_paths,
        )
        built_image_path = _convert_document(
            build_dir=build_dir,
            image_format=format,
        )
        manage_shell.run_fn(
            fn=save_image.save_image,
            purpose="save the image next to the source",
            fn_kwargs={
                "built_image_path": built_image_path,
                "image_path": image_path,
                "image_format": format,
            },
            items={"image": image_path},
        )
    manage_log.log_outcome(
        "rendered the image",
        status=manage_log.OutcomeStatus.SUCCESS,
        items={"image": image_path},
    )


## } MODULE
