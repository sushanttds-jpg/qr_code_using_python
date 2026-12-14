import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import generate_qr

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


class TestMakeQr(unittest.TestCase):
    def test_writes_a_png(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "out.png"
            generate_qr.make_qr("https://example.com", path)
            self.assertTrue(path.read_bytes().startswith(PNG_SIGNATURE))

    def test_different_text_gives_a_different_image(self):
        with tempfile.TemporaryDirectory() as tmp:
            a, b = Path(tmp) / "a.png", Path(tmp) / "b.png"
            generate_qr.make_qr("first", a)
            generate_qr.make_qr("second", b)
            self.assertNotEqual(a.read_bytes(), b.read_bytes())

    def test_empty_and_blank_text_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            for text in ["", "   ", "\n"]:
                with self.subTest(text=repr(text)):
                    with self.assertRaises(ValueError):
                        generate_qr.make_qr(text, Path(tmp) / "x.png")
            self.assertEqual(list(Path(tmp).iterdir()), [])


class TestCommandLine(unittest.TestCase):
    def test_text_and_output_arguments(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "cli.png"
            with mock.patch("builtins.print"):
                code = generate_qr.main(["hello", "-o", str(out)])
            self.assertEqual(code, 0)
            self.assertTrue(out.exists())

    def test_empty_text_returns_an_error_code(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch("builtins.print"):
            self.assertEqual(generate_qr.main(["  ", "-o", str(Path(tmp) / "x.png")]), 1)

    def test_asks_for_text_when_no_argument_is_given(self):
        with tempfile.TemporaryDirectory() as tmp, mock.patch("builtins.print"):
            out = Path(tmp) / "asked.png"
            with mock.patch("builtins.input", return_value="typed text"):
                self.assertEqual(generate_qr.main(["-o", str(out)]), 0)
            self.assertTrue(out.exists())

    def test_default_output_name(self):
        self.assertEqual(generate_qr.parse_args(["x"]).output, "image.png")


if __name__ == "__main__":
    unittest.main()
