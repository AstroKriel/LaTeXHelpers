## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import re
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


def _read_svg_width(
    svg_path: Path,
) -> float:
    width_match = re.search(r'<svg[^>]* width="([0-9.]+)pt"', svg_path.read_text())
    assert width_match is not None
    return float(width_match.group(1))


@unittest.skipUnless(_check_programs_are_installed(), "needs pdflatex and pdftocairo")
class TestRender(unittest.TestCase):

    def setUp(
        self,
    ) -> None:
        manage_log.set_log_file_path(log_file_path=None)
        temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(temporary_directory.cleanup)
        ## a space in the folder name must not reach LaTeX
        self.talk_dir: Path = Path(temporary_directory.name) / "my talk"
        self.talk_dir.mkdir()

    def _render_content(
        self,
        *,
        content_text: str,
        module_entries: list[str],
        image_format: image_settings.ImageFormat = image_settings.ImageFormat.SVG,
    ) -> Path:
        (self.talk_dir / "bragi.toml").write_text(f"modules = {module_entries}\n")
        source_path = self.talk_dir / "energy.tex"
        source_path.write_text(content_text)
        render.render(
            source_path=source_path,
            format=image_format,
        )
        return source_path.with_suffix(f".{image_format.value}")

    def test_every_format_starts_with_its_signature(
        self,
    ) -> None:
        signatures = {
            image_settings.ImageFormat.SVG: b"<?xml",
            image_settings.ImageFormat.PDF: b"%PDF",
            image_settings.ImageFormat.PNG: b"\x89PNG",
        }
        for image_format, signature in signatures.items():
            image_path = self._render_content(
                content_text="\\[ \\mDiv{\\mVector{b}} = 0 \\]",
                module_entries=["@templates/modules/math.tex"],
                image_format=image_format,
            )
            self.assertTrue(image_path.read_bytes().startswith(signature), image_format.value)

    def test_display_maths_is_cropped_to_its_content(
        self,
    ) -> None:
        for content_text in [
            "\\[ a = b \\]",
            "\\begin{equation} a = b \\label{eqn:a} \\end{equation}",
            "\\begin{align} a &= b \\label{eqn:a} \\\\ c &= d \\notag \\end{align}",
            "\\begin{gather*} a = b \\end{gather*}",
            "\\begin{alignat}{2} a &= b \\end{alignat}",
        ]:
            image_path = self._render_content(
                content_text=content_text,
                module_entries=["@templates/modules/math.tex"],
            )
            self.assertLess(_read_svg_width(image_path), 120, content_text)

    def test_every_shared_module_renders_its_kind_of_content(
        self,
    ) -> None:
        (self.talk_dir / "speeds.dat").write_text("t v\n0 1\n1 3\n")
        contents = {
            "drafting": "\\hl{highlighted}",
            "diagrams": "\\begin{tikzpicture} \\draw[RoyalBlue] (0,0) -- (1,1); \\end{tikzpicture}",
            "graphs": "\\begin{tikzpicture} \\begin{axis} \\addplot table {speeds.dat}; \\end{axis} \\end{tikzpicture}",
            "tables": "\\begin{tabular}{ll} \\toprule a & b \\\\ \\bottomrule \\end{tabular}",
            "code": "\\begin{lstlisting}[language=Python]\ndef f(x):\n\n    return x\n\\end{lstlisting}\n",
        }
        for module_name, content_text in contents.items():
            image_path = self._render_content(
                content_text=content_text,
                module_entries=["@templates/modules/colour.tex", f"@templates/modules/{module_name}.tex"],
            )
            self.assertTrue(image_path.is_file(), module_name)
            image_path.unlink()

    def test_own_module_adds_to_the_shared_ones(
        self,
    ) -> None:
        (self.talk_dir / "my-macros.tex").write_text("\\newcommand{\\talkField}{\\mVector{b}}\n")
        image_path = self._render_content(
            content_text="$\\talkField$",
            module_entries=["@templates/modules/math.tex", "./my-macros.tex"],
        )
        self.assertTrue(image_path.is_file())

    def test_symbols_module_adds_to_the_maths_one(
        self,
    ) -> None:
        image_path = self._render_content(
            content_text="$\\mSonicMach = 2$",
            module_entries=["@templates/modules/math.tex", "@templates/modules/symbols.tex"],
        )
        self.assertTrue(image_path.is_file())

    def test_module_without_what_it_needs_stops_the_run(
        self,
    ) -> None:
        with self.assertRaises(SystemExit):
            self._render_content(
                content_text="$a$",
                module_entries=["@templates/modules/graphs.tex"],
            )

    def test_missing_settings_file_stops_the_run(
        self,
    ) -> None:
        source_path = self.talk_dir / "energy.tex"
        source_path.write_text("$a$")
        with self.assertRaises(SystemExit):
            render.render(
                source_path=source_path,
                format=image_settings.ImageFormat.SVG,
            )

    def test_only_the_image_is_added(
        self,
    ) -> None:
        self._render_content(
            content_text="$a + b$",
            module_entries=[],
        )
        file_names = sorted(_path.name for _path in self.talk_dir.iterdir())
        self.assertEqual(file_names, ["bragi.toml", "energy.svg", "energy.tex"])

    def test_latex_error_stops_the_run_and_keeps_the_earlier_image(
        self,
    ) -> None:
        image_path = self._render_content(
            content_text="$a + b$",
            module_entries=[],
        )
        earlier_image = image_path.read_bytes()
        with self.assertRaises(SystemExit):
            self._render_content(
                content_text="\\nosuchmacro",
                module_entries=[],
            )
        self.assertEqual(image_path.read_bytes(), earlier_image)

##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
