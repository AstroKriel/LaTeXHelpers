## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest
from pathlib import Path

## local
from bragi import (
    create_document,
    image_settings,
    render_settings,
)

##
## === TEST SUITE
##


class TestCheckHasContent(unittest.TestCase):

    def test_maths_with_comments(
        self,
    ) -> None:
        self.assertTrue(create_document.check_has_content("% note\n$a + b$\n"))

    def test_only_comments_and_white_space(
        self,
    ) -> None:
        for content_text in ["", "\n  \n", "% note\n\n  % note\n"]:
            self.assertFalse(create_document.check_has_content(content_text), content_text)


class TestCreateDocumentText(unittest.TestCase):

    def setUp(
        self,
    ) -> None:
        settings = render_settings.RenderSettings(
            module_paths=(Path("/library/math.tex"), Path("/my talk/my-macros.tex")),
            text_style=image_settings.TextStyle(
                font_size=24,
                colour="1A1A1A",
            ),
        )
        self.document_text: str = create_document.create_document_text(settings)

    def test_text_style_is_applied(
        self,
    ) -> None:
        self.assertIn(r"\scalebox{2.4000}", self.document_text)
        self.assertIn(r"\color[HTML]{1A1A1A}", self.document_text)

    def test_modules_load_in_order_and_before_the_packages_of_bragi(
        self,
    ) -> None:
        load_lines = [
            r"\subimport{module-1/}{math.tex}",
            r"\subimport{module-2/}{my-macros.tex}",
            r"\usepackage{graphicx}",
            r"\usepackage{xcolor}",
        ]
        document_lines = self.document_text.splitlines()
        line_indices = [document_lines.index(_load_line) for _load_line in load_lines]
        self.assertEqual(line_indices, sorted(line_indices))

##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
