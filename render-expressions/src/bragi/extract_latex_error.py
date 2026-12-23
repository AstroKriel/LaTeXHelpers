## { MODULE

##
## === DEPENDENCIES
##

## stdlib
import re

##
## === LATEX LOG
##

## with `-file-line-error`, an error opens with `<file>:<line>: <message>`; a fatal error may still open with `!`
_ERROR_START_PATTERN = re.compile(r"^(\S+\.\w+:\d+: |! )")
## the last lines of an error show where TeX stopped: `l.<line> <what it had read>`, then what it had not
_ERROR_POSITION_PATTERN = re.compile(r"^l\.\d+ ")
## advice for someone typing at the TeX prompt, and lines that only trace how TeX got there
_NOISE_PATTERN = re.compile(r"^(See the .* for explanation\.|Type  H <return>.*|\s*\.\.\.\s*)$")


def extract_latex_error(
    log_text: str,
) -> str | None:
    """Return the first error in a LaTeX log, up to the source line it points at; `None` if there is no error."""
    log_lines = log_text.splitlines()
    error_line_indices = [
        _line_index for _line_index, _line in enumerate(log_lines)
        if _ERROR_START_PATTERN.match(_line) is not None
    ]
    log_has_error = len(error_line_indices) > 0
    if not log_has_error:
        return None
    error_lines: list[str] = []
    for line in log_lines[error_line_indices[0]:]:
        error_lines.append(line.rstrip())
        line_is_position = _ERROR_POSITION_PATTERN.match(line) is not None
        if line_is_position:
            break
    return "\n".join(
        _line for _line in error_lines
        if (_line.strip() != "") and (_NOISE_PATTERN.match(_line) is None)
    )


## } MODULE
