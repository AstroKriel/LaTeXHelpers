## { MODULE

##
## === DEPENDENCIES
##

## stdlib
import string
from dataclasses import dataclass
from enum import Enum

##
## === DATA TYPES
##


class ImageFormat(str, Enum):
    SVG = "svg"
    PDF = "pdf"
    PNG = "png"


@dataclass(frozen=True)
class TextStyle:
    """
    How the text of an expression looks.

    Fields
    ---
    - `font_size`:
        In points; at least 1.

    - `colour`:
        Six hex digits, e.g. `1A1A1A`, without a leading `#`.
    """
    font_size: int
    colour: str

    def __post_init__(
        self,
    ) -> None:
        if self.font_size < 1:
            raise ValueError(f"`font_size` must be at least 1; got `{self.font_size}`.")
        characters_are_hex = all((_character in string.hexdigits) for _character in self.colour)
        colour_is_valid = characters_are_hex and (len(self.colour) == 6)
        if not colour_is_valid:
            raise ValueError(f"`colour` must be six hex digits, e.g. `1A1A1A`; got `{self.colour}`.")


## } MODULE
