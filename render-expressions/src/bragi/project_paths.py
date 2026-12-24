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


def get_preamble_dir() -> Path:
    """
    Return `preamble/` of the clone that bragi is installed from.

    Only an editable install runs from the clone; any other install has no `preamble/`, and raises.
    """
    preamble_dir = _REPO_DIR / "preamble"
    if not preamble_dir.is_dir():
        raise FileNotFoundError(
            f"`preamble/` not found: {preamble_dir}; install bragi from its clone with `uv tool install --editable .`.",
        )
    return preamble_dir


## } MODULE
