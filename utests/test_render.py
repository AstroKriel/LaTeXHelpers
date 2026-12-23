## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import shutil
import tempfile
import unittest
from pathlib import Path

## personal
from huginn import manage_log

## local
from bragi import image_settings
from bragi.cmds import render

##
## === TEST SUITE
##


def _check_programs_are_installed() -> bool:
    return all(shutil.which(_program_name) is not None for _program_name in ["pdflatex", "pdftocairo"])


@unittest.skipUnless(_check_programs_are_installed(), "needs pdflatex and pdftocairo")
class TestRender(unittest.TestCase):

    def setUp(
        self,
    ) -> None:
        manage_log.set_log_file_path(log_file_path=None)
        temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(temporary_directory.cleanup)
        ## a space in the folder name must not reach LaTeX
        self.expression_dir: Path = Path(temporary_directory.name) / "my talk"
        self.expression_dir.mkdir()

    def _render_expression(
        self,
        *,
        expression_text: str,
        image_format: image_settings.ImageFormat,
    ) -> Path:
        expression_path = self.expression_dir / "energy.tex"
        expression_path.write_text(expression_text)
        render.render(
            expression_path=expression_path,
            format=image_format,
            font_size=render.DEFAULT_FONT_SIZE,
            colour=render.DEFAULT_COLOUR,
        )
        return expression_path.with_suffix(f".{image_format.value}")

    def test_every_format_starts_with_its_signature(
        self,
    ) -> None:
        signatures = {
            image_settings.ImageFormat.SVG: b"<?xml",
            image_settings.ImageFormat.PDF: b"%PDF",
            image_settings.ImageFormat.PNG: b"\x89PNG",
        }
        for image_format, signature in signatures.items():
            image_path = self._render_expression(
                expression_text="\\mDiv{\\mVector{b}} &= 0 \\\\\n\n\\mCurl{\\mVector{b}} &= \\mVector{j}\n",
                image_format=image_format,
            )
            self.assertTrue(image_path.read_bytes().startswith(signature), image_format.value)

    def test_only_the_image_is_added(
        self,
    ) -> None:
        self._render_expression(
            expression_text="a + b",
            image_format=image_settings.ImageFormat.SVG,
        )
        file_names = sorted(_path.name for _path in self.expression_dir.iterdir())
        self.assertEqual(file_names, ["energy.svg", "energy.tex"])

    def test_latex_error_stops_the_run_and_keeps_the_earlier_image(
        self,
    ) -> None:
        image_path = self._render_expression(
            expression_text="a + b",
            image_format=image_settings.ImageFormat.SVG,
        )
        earlier_image = image_path.read_bytes()
        with self.assertRaises(SystemExit):
            self._render_expression(
                expression_text="\\nosuchmacro",
                image_format=image_settings.ImageFormat.SVG,
            )
        self.assertEqual(image_path.read_bytes(), earlier_image)

##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
