## { MODULE

##
## === DEPENDENCIES
##

## stdlib
import tomllib
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

## local
from bragi import image_settings

##
## === SETTINGS FILE
##

SETTINGS_FILE_NAME = "bragi.toml"
_TEMPLATES_PREFIX = "@templates/"
_RELATIVE_PREFIXES = ("./", "../")
_MODULES_KEY = "modules"
_COLOUR_KEY = "colour"
_FONT_SIZE_KEY = "font-size"
_KNOWN_KEYS = (_MODULES_KEY, _COLOUR_KEY, _FONT_SIZE_KEY)
_DEFAULT_COLOUR = "000000"
_DEFAULT_FONT_SIZE = 24

##
## === DATA TYPES
##


@dataclass(frozen=True)
class RenderSettings:
    """What `bragi.toml` says: the module files to load, in order, and how the text looks."""
    module_paths: tuple[Path, ...]
    text_style: image_settings.TextStyle


##
## === READING
##


def _ensure_keys_are_known(
    settings: Mapping[str, object],
) -> None:
    unknown_keys = [_key for _key in settings if _key not in _KNOWN_KEYS]
    settings_have_unknown_keys = len(unknown_keys) > 0
    if settings_have_unknown_keys:
        known_keys_text = ", ".join(f"`{_key}`" for _key in _KNOWN_KEYS)
        raise ValueError(f"settings must be among {known_keys_text}; got `{unknown_keys[0]}`.")


def _get_module_entries(
    settings: Mapping[str, object],
) -> list[str]:
    entries = settings.get(_MODULES_KEY)
    if not isinstance(entries, list):
        raise ValueError(f"`{_MODULES_KEY}` must be a list of paths, e.g. `[\"@templates/modules/math.tex\"]`; got `{entries}`.")
    module_entries: list[str] = []
    for entry in entries:  # pyright: ignore[reportUnknownVariableType]
        if not isinstance(entry, str):
            raise ValueError(f"`{_MODULES_KEY}` must hold only paths in quotes; got `{entry}`.")
        if entry in module_entries:
            raise ValueError(f"`{_MODULES_KEY}` must list each module once; got `{entry}` twice.")
        module_entries.append(entry)
    return module_entries


def _resolve_module_path(
    *,
    module_entry: str,
    settings_dir: Path,
    templates_dir: Path,
) -> Path:
    """Return the file a module entry points to; nothing is searched for."""
    if module_entry.startswith(_TEMPLATES_PREFIX):
        module_path = templates_dir / module_entry.removeprefix(_TEMPLATES_PREFIX)
    elif module_entry.startswith(_RELATIVE_PREFIXES):
        module_path = settings_dir / module_entry
    else:
        raise ValueError(f"module paths must start with `@templates/`, `./`, or `../`; got `{module_entry}`.")
    module_path = module_path.resolve()
    path_is_tex_file = (module_path.suffix == ".tex") and module_path.is_file()
    if not path_is_tex_file:
        raise ValueError(f"module must be an existing `.tex` file: `{module_entry}`; got {module_path}.")
    return module_path


def _get_text_style(
    settings: Mapping[str, object],
) -> image_settings.TextStyle:
    colour = settings.get(_COLOUR_KEY, _DEFAULT_COLOUR)
    font_size = settings.get(_FONT_SIZE_KEY, _DEFAULT_FONT_SIZE)
    if not isinstance(colour, str):
        raise ValueError(f"`{_COLOUR_KEY}` must be six hex digits in quotes, e.g. `\"1A1A1A\"`; got `{colour}`.")
    ## `bool` is an `int` in Python
    if (not isinstance(font_size, int)) or isinstance(font_size, bool):
        raise ValueError(f"`{_FONT_SIZE_KEY}` must be a whole number of points; got `{font_size}`.")
    return image_settings.TextStyle(
        font_size=font_size,
        colour=colour,
    )


def load_render_settings(
    settings_path: Path,
    *,
    templates_dir: Path,
) -> RenderSettings:
    """Read `bragi.toml`; raise `ValueError` for anything it cannot mean, and `FileNotFoundError` if it is missing."""
    settings_text = settings_path.read_text(encoding="utf-8")
    ## a syntax error is a `tomllib.TOMLDecodeError`, which is a `ValueError`
    settings: dict[str, object] = tomllib.loads(settings_text)
    _ensure_keys_are_known(settings)
    module_paths = tuple(
        _resolve_module_path(
            module_entry=_module_entry,
            settings_dir=settings_path.parent,
            templates_dir=templates_dir,
        ) for _module_entry in _get_module_entries(settings)
    )
    return RenderSettings(
        module_paths=module_paths,
        text_style=_get_text_style(settings),
    )


## } MODULE
