## { U-TEST

##
## === DEPENDENCIES
##

## stdlib
import tempfile
import unittest
from pathlib import Path

## local
from bragi import render_settings

##
## === TEST SUITE
##


class _TestWithSettingsFile(unittest.TestCase):

    def setUp(
        self,
    ) -> None:
        temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(temporary_directory.cleanup)
        root_dir = Path(temporary_directory.name).resolve()
        self.templates_dir: Path = root_dir / "templates"
        self.talk_dir: Path = root_dir / "talks" / "my talk"
        for module_path in [
            self.templates_dir / "math.tex",
            self.talk_dir / "math.tex",
            self.talk_dir.parent / "shared.tex",
        ]:
            module_path.parent.mkdir(parents=True, exist_ok=True)
            module_path.touch()

    def _load_settings(
        self,
        settings_text: str,
    ) -> render_settings.RenderSettings:
        settings_path = self.talk_dir / render_settings.SETTINGS_FILE_NAME
        settings_path.write_text(settings_text)
        return render_settings.load_render_settings(
            settings_path,
            templates_dir=self.templates_dir,
        )


class TestLoadRenderSettings_Accepted(_TestWithSettingsFile):

    def test_each_path_is_the_file_it_names_in_the_order_listed(
        self,
    ) -> None:
        settings = self._load_settings('modules = ["./math.tex", "@templates/math.tex", "../shared.tex"]')
        self.assertEqual(
            settings.module_paths,
            (
                self.talk_dir / "math.tex",
                self.templates_dir / "math.tex",
                self.talk_dir.parent / "shared.tex",
            ),
        )

    def test_text_style(
        self,
    ) -> None:
        settings = self._load_settings('modules = []\ncolour = "FFFFFF"\nfont-size = 32')
        self.assertEqual(settings.text_style.colour, "FFFFFF")
        self.assertEqual(settings.text_style.font_size, 32)

    def test_text_style_when_not_given(
        self,
    ) -> None:
        settings = self._load_settings("modules = []")
        self.assertEqual(settings.text_style.colour, "000000")
        self.assertEqual(settings.text_style.font_size, 24)


class TestLoadRenderSettings_Rejected(_TestWithSettingsFile):

    def test_invalid_settings(
        self,
    ) -> None:
        for settings_text in [
            "",
            "modules = [",
            'modules = "@templates/math.tex"',
            "modules = [1]",
            'modules = ["math"]',
            'modules = ["@templates/missing.tex"]',
            'modules = ["@templates/math"]',
            'modules = ["./math.tex", "./math.tex"]',
            "modules = []\ncolour = 0",
            'modules = []\ncolour = "white"',
            'modules = []\nfont-size = "24"',
            "modules = []\nfont-size = true",
            "modules = []\nfont-size = 0",
            'modules = []\ncolor = "FFFFFF"',
        ]:
            with self.assertRaises(ValueError, msg=settings_text):
                self._load_settings(settings_text)

##
## === ENTRY POINT
##

if __name__ == "__main__":
    unittest.main()

## } U-TEST
