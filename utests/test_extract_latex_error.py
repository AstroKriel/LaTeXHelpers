## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import unittest

## local
from bragi import extract_latex_error

##
## === TEST SUITE
##


class TestExtractLatexError(unittest.TestCase):

    def test_error_ends_at_the_source_line(
        self,
    ) -> None:
        log_text = (
            "(./document.tex\n"
            "./expression.tex:3: Undefined control sequence.\n"
            "l.3 + \\nosuchmacro\n"
            "                  {x}\n"
            "Here is how much of TeX's memory you used:\n"
        )
        latex_error = extract_latex_error.extract_latex_error(log_text)
        self.assertEqual(latex_error, "./expression.tex:3: Undefined control sequence.\nl.3 + \\nosuchmacro")

    def test_log_without_error(
        self,
    ) -> None:
        self.assertIsNone(extract_latex_error.extract_latex_error("Output written on document.pdf (1 page).\n"))

##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
