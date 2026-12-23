## { MODULE

##
## === DEPENDENCIES
##

## stdlib
from pathlib import Path

##
## === PATHS
##

_PACKAGE_DIR = Path(__file__).resolve().parent
_HEADER_FILE_NAME = "header.tex"


def get_header_dir() -> Path:
    """
    Return the folder of the bragi header.

    An installed package carries its own copy; an editable install, or a run from the repo, uses
    `templates/header/` of the repo, so an edited macro applies to the next render.
    """
    packaged_header_dir = _PACKAGE_DIR / "header"
    repo_header_dir = _PACKAGE_DIR.parents[2] / "templates" / "header"
    for header_dir in [packaged_header_dir, repo_header_dir]:
        header_exists = (header_dir / _HEADER_FILE_NAME).is_file()
        if header_exists:
            return header_dir
    raise FileNotFoundError(
        f"bragi header not found: `{_HEADER_FILE_NAME}`; searched in {packaged_header_dir} and {repo_header_dir}.",
    )


## } MODULE
