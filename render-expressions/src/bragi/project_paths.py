## { MODULE

##
## === DEPENDENCIES
##

## stdlib
from pathlib import Path

##
## === PATHS
##

_REPO_DIR = Path(__file__).resolve().parents[3]


def get_templates_dir() -> Path:
    """
    Return `templates/` of the clone that bragi is installed from.

    Only an editable install runs from the clone; any other install has no `templates/`, and raises.
    """
    templates_dir = _REPO_DIR / "templates"
    if not templates_dir.is_dir():
        raise FileNotFoundError(
            f"`templates/` not found: {templates_dir}; install bragi from its clone with `uv tool install --editable .`.",
        )
    return templates_dir


## } MODULE
