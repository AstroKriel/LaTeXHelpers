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

    def test_advice_for_the_tex_prompt_is_left_out(
        self,
    ) -> None:
        log_text = (
            "./module-1/graphs.tex:2: Package bragi Error: this module needs a package.\n"
            "\n"
            "See the bragi package documentation for explanation.\n"
            "Type  H <return>  for immediate help.\n"
            " ...                                              \n"
            "l.2 \\bragiNeedsPackage\n"
        )
        latex_error = extract_latex_error.extract_latex_error(log_text)
        self.assertEqual(
            latex_error,
            "./module-1/graphs.tex:2: Package bragi Error: this module needs a package.\nl.2 \\bragiNeedsPackage",
        )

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
