## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest

## local
from bragi import image_settings

##
## === TEST SUITE
##


class TestTextStyle(unittest.TestCase):

    def test_invalid_colours_are_rejected(
        self,
    ) -> None:
        for colour in ["", "FFF", "GGGGGG", "#FFFFFF", "FFFFFFFF"]:
            with self.assertRaises(ValueError, msg=colour):
                image_settings.TextStyle(
                    font_size=24,
                    colour=colour,
                )

    def test_font_size_below_one_is_rejected(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            image_settings.TextStyle(
                font_size=0,
                colour="000000",
            )

##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
