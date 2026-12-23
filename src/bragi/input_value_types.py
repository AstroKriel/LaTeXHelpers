## { MODULE

##
## === DEPENDENCIES
##

## stdlib
import argparse
from typing import ClassVar

## personal
from huginn import cmd_args

## local
from bragi import image_settings

##
## === CONVERSIONS
##


def _convert_str_to_image_format(
    text: str,
) -> image_settings.ImageFormat:
    try:
        return image_settings.ImageFormat(text.lower())
    except ValueError as error:
        format_names = ", ".join(_image_format.value for _image_format in image_settings.ImageFormat)
        raise argparse.ArgumentTypeError(f"format must be one of {format_names}; got `{text}`.") from error


def _convert_str_to_colour(
    text: str,
) -> str:
    """Return the hex digits of a colour, dropping the leading `#` that colour pickers add."""
    return text.removeprefix("#").upper()


##
## === INPUT VALUE TYPES
##


class InputValueTypes(cmd_args.InputValueTypes):
    IMAGE_FORMAT: ClassVar[cmd_args.InputValueType] = cmd_args.InputValueType(
        placeholder_name="format",
        convert_fn=_convert_str_to_image_format,
    )
    COLOUR: ClassVar[cmd_args.InputValueType] = cmd_args.InputValueType(
        placeholder_name="hex",
        convert_fn=_convert_str_to_colour,
    )


## } MODULE
