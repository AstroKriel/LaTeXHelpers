## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest

## local
from bragi import save_image

##
## === TEST SUITE
##


class TestAddSvgSizeUnits(unittest.TestCase):

    def test_only_the_size_of_the_image_gains_a_unit(
        self,
    ) -> None:
        svg_text = '<?xml version="1.0"?><svg width="21.5" height="6" stroke-width="2"><rect width="3" height="4"/></svg>'
        sized_svg_text = save_image.add_svg_size_units(svg_text)
        self.assertIn('<svg width="21.5pt" height="6pt"', sized_svg_text)
        self.assertIn('<rect width="3" height="4"/>', sized_svg_text)

    def test_existing_units_are_kept(
        self,
    ) -> None:
        svg_text = '<svg width="21.5pt" height="6pt"></svg>'
        self.assertEqual(save_image.add_svg_size_units(svg_text), svg_text)

    def test_text_without_an_svg_tag_is_rejected(
        self,
    ) -> None:
        with self.assertRaises(ValueError):
            save_image.add_svg_size_units("<html></html>")

##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
