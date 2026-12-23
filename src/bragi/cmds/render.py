## { MODULE

##
## === DEPENDENCIES
##

## stdlib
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
    save_image,
)

##
## === SETTINGS
##

DEFAULT_FONT_SIZE = 24
DEFAULT_COLOUR = "000000"
_PNG_DOTS_PER_INCH = 600
## stops an expression that sends TeX into an endless loop
_LATEX_TIMEOUT_SECONDS = 120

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


def _read_expression(
    expression_path: Path,
) -> str:
    path_is_tex_file = (expression_path.suffix == ".tex") and expression_path.is_file()
    if not path_is_tex_file:
        manage_log.exit_with_error(f"expression must be an existing `.tex` file; got {expression_path}.")
    expression_text = expression_path.read_text(encoding="utf-8")
    expression_has_maths = create_document.check_has_maths(expression_text)
    if not expression_has_maths:
        manage_log.exit_with_error(f"there is no maths in {expression_path}.")
    return expression_text


def _get_text_style(
    *,
    font_size: int,
    colour: str,
) -> image_settings.TextStyle:
    try:
        return image_settings.TextStyle(
            font_size=font_size,
            colour=colour,
        )
    except ValueError as error:
        manage_log.exit_with_error(str(error))


##
## === BUILDING
##


def _exit_with_latex_error(
    *,
    build_dir: Path,
    expression_path: Path,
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
        latex_error = latex_error.replace(f"./{create_document.EXPRESSION_FILE_NAME}", expression_path.name)
        manage_log.exit_with_error(f"LaTeX could not compile the expression.\n{latex_error}")


def _compile_document(
    *,
    build_dir: Path,
    expression_path: Path,
) -> None:
    try:
        manage_shell.run_cmd_and_capture_output(
            cmd_parts=[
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
            expression_path=expression_path,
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


def render(
    *,
    expression_path: Path,
    format: image_settings.ImageFormat,
    font_size: int,
    colour: str,
) -> None:
    """Render the expression in a `.tex` file into an image next to it."""
    manage_log.log_task(f"rendering {expression_path}")
    text_style = _get_text_style(
        font_size=font_size,
        colour=colour,
    )
    expression_text = _read_expression(expression_path)
    _ensure_programs_are_installed(format)
    image_path = expression_path.with_suffix(f".{format.value}")
    with tempfile.TemporaryDirectory(prefix="bragi_") as build_dir_text:
        build_dir = Path(build_dir_text)
        manage_shell.run_fn(
            fn=create_document.save_document,
            purpose="wrap the expression in a LaTeX document",
            fn_kwargs={
                "build_dir": build_dir,
                "header_dir": project_paths.get_header_dir(),
                "expression_text": expression_text,
                "text_style": text_style,
            },
            items={"folder": build_dir},
        )
        _compile_document(
            build_dir=build_dir,
            expression_path=expression_path,
        )
        built_image_path = _convert_document(
            build_dir=build_dir,
            image_format=format,
        )
        manage_shell.run_fn(
            fn=save_image.save_image,
            purpose="save the image next to the expression",
            fn_kwargs={
                "built_image_path": built_image_path,
                "image_path": image_path,
                "image_format": format,
            },
            items={"image": image_path},
        )
    manage_log.log_outcome(
        "rendered the expression",
        status=manage_log.OutcomeStatus.SUCCESS,
        items={"image": image_path},
    )


## } MODULE
