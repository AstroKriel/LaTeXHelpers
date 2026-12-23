## { MODULE

##
## === DEPENDENCIES
##

## stdlib
import re
import shutil
from pathlib import Path

## local
from bragi import image_settings

##
## === SVG SIZE
##

_SVG_TAG_PATTERN = re.compile(r"<svg\b[^>]*>")
_UNITLESS_SIZE_PATTERN = re.compile(r'\b(width|height)="([0-9.]+)"')


def add_svg_size_units(
    svg_text: str,
) -> str:
    """
    Return the SVG with its width and height in points; a size that already has a unit is kept.

    `pdftocairo` measures in points but may leave the unit out. A size without a unit is in pixels, so a program
    that takes 96 pixels per inch, such as LibreOffice, draws the image at 75% of its size.
    """
    svg_tag_match = _SVG_TAG_PATTERN.search(svg_text)
    if svg_tag_match is None:
        raise ValueError("`svg_text` must hold an `<svg>` tag.")
    svg_tag = _UNITLESS_SIZE_PATTERN.sub(r'\1="\2pt"', svg_tag_match.group())
    return svg_text[:svg_tag_match.start()] + svg_tag + svg_text[svg_tag_match.end():]


##
## === SAVING
##


def save_image(
    *,
    built_image_path: Path,
    image_path: Path,
    image_format: image_settings.ImageFormat,
) -> None:
    """Save the finished image, replacing the one from an earlier render."""
    if image_format is image_settings.ImageFormat.SVG:
        svg_text = built_image_path.read_text(encoding="utf-8")
        image_path.write_text(
            add_svg_size_units(svg_text),
            encoding="utf-8",
        )
    else:
        shutil.copyfile(built_image_path, image_path)


## } MODULE
