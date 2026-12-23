## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest

## local
from bragi import create_document, image_settings

##
## === TEST SUITE
##


class TestFillBlankLines(unittest.TestCase):

    def test_blank_lines_become_comments_and_line_numbers_are_kept(
        self,
    ) -> None:
        filled_text = create_document.fill_blank_lines("a\n\n   \n+ b\n")
        self.assertEqual(filled_text, "a\n%\n%\n+ b\n")


class TestCheckHasMaths(unittest.TestCase):

    def test_maths_with_comments(
        self,
    ) -> None:
        self.assertTrue(create_document.check_has_maths("% note\na + b\n"))

    def test_only_comments_and_white_space(
        self,
    ) -> None:
        for expression_text in ["", "\n  \n", "% note\n\n  % note\n"]:
            self.assertFalse(create_document.check_has_maths(expression_text), expression_text)


class TestCreateDocumentText(unittest.TestCase):

    def test_text_style_is_applied(
        self,
    ) -> None:
        text_style = image_settings.TextStyle(
            font_size=24,
            colour="1A1A1A",
        )
        document_text = create_document.create_document_text(text_style)
        self.assertIn(r"\scalebox{2.4000}", document_text)
        self.assertIn(r"\color[HTML]{1A1A1A}", document_text)

##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
