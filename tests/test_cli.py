import io
import unittest
from contextlib import redirect_stdout

from uuidgen_cli.cli import main


class TestCli(unittest.TestCase):
    def test_default_prints_one_uuid(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            code = main([])
        lines = out.getvalue().strip().splitlines()
        self.assertEqual(code, 0)
        self.assertEqual(len(lines), 1)
        self.assertEqual(len(lines[0]), 36)

    def test_count_flag(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            main(["--count", "4"])
        lines = out.getvalue().strip().splitlines()
        self.assertEqual(len(lines), 4)

    def test_upper_flag(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            main(["--upper"])
        line = out.getvalue().strip()
        self.assertEqual(line, line.upper())

    def test_no_dashes_flag(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            main(["--no-dashes"])
        line = out.getvalue().strip()
        self.assertNotIn("-", line)
        self.assertEqual(len(line), 32)

    def test_version_1_flag(self) -> None:
        out = io.StringIO()
        with redirect_stdout(out):
            main(["--version", "1"])
        line = out.getvalue().strip()
        self.assertEqual(line[14], "1")

    def test_invalid_count_returns_2(self) -> None:
        code = main(["--count", "0"])
        self.assertEqual(code, 2)

    def test_invalid_version_causes_argparse_error(self) -> None:
        with self.assertRaises(SystemExit) as ctx:
            main(["--version", "9"])
        self.assertEqual(ctx.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
