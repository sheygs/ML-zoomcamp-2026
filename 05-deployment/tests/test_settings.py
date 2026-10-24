from __future__ import annotations

import itertools
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from lead_scoring.settings import get_setting, read_env_file

# Each line with the key and value that `uv run --env-file` produces for it.
UV_PARSED_LINES = [
    ("PLAIN=value", "PLAIN", "value"),
    ("INLINE=artifacts # frozen model", "INLINE", "artifacts"),
    ("HASH=v#c", "HASH", "v#c"),
    ('DQ="value # not a comment" # comment', "DQ", "value # not a comment"),
    ("SQ='single $HOME # literal' # comment", "SQ", "single $HOME # literal"),
    ('ESCAPED="a\\"b\\\\c"', "ESCAPED", 'a"b\\c'),
    ("export EXPORTED=yes", "EXPORTED", "yes"),
    ("  INDENTED=yes", "INDENTED", "yes"),
    ("SPACED = spaced", "SPACED", "spaced"),
    ("EMPTY=", "EMPTY", ""),
]


class EnvFileTestCase(unittest.TestCase):
    def setUp(self) -> None:
        tmp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(tmp_dir.cleanup)
        self.tmp_path = Path(tmp_dir.name)
        self.file_numbers = itertools.count()

    def write_env(self, text: str) -> Path:
        # read_env_file caches by path, so every write gets a fresh file.
        path = self.tmp_path / f"{next(self.file_numbers)}.env"
        path.write_text(text, encoding="utf-8")
        return path


class ReadEnvFileTest(EnvFileTestCase):
    def test_lines_parse_like_uv(self) -> None:
        for line, key, expected in UV_PARSED_LINES:
            with self.subTest(line=line):
                values = read_env_file(self.write_env(line + "\n"))

                self.assertEqual(values, {key: expected})

    def test_comments_and_blank_lines_are_skipped(self) -> None:
        values = read_env_file(self.write_env("# comment\n\nKEY=value\n"))

        self.assertEqual(values, {"KEY": "value"})

    def test_variables_expand_outside_single_quotes(self) -> None:
        path = self.write_env(
            "FIRST=one\n"
            'FROM_FILE="${FIRST}-two"\n'
            "FROM_ENV=${ZZ_BASE}/x\n"
            "LITERAL='${ZZ_BASE}/x'\n"
            "MISSING=${ZZ_UNSET}/x\n"
            "BARE=$ZZ_BASE/x\n"
        )
        with mock.patch.dict(os.environ, {"ZZ_BASE": "/base", "ZZ": "zz"}):
            os.environ.pop("ZZ_UNSET", None)
            values = read_env_file(path)

        self.assertEqual(values["FROM_FILE"], "one-two")
        self.assertEqual(values["FROM_ENV"], "/base/x")
        self.assertEqual(values["LITERAL"], "${ZZ_BASE}/x")
        self.assertEqual(values["MISSING"], "/x")
        # uv reads a bare $NAME as letters and digits only: $ZZ, then "_BASE".
        self.assertEqual(values["BARE"], "zz_BASE/x")

    def test_malformed_line_warns_and_stops_like_uv(self) -> None:
        for bad_line in ("BAD=two words", 'BAD="unterminated'):
            with self.subTest(bad_line=bad_line):
                path = self.write_env(f"GOOD=1\n{bad_line}\nAFTER=2\n")

                with self.assertWarns(UserWarning):
                    values = read_env_file(path)

                self.assertEqual(values, {"GOOD": "1"})


class GetSettingTest(EnvFileTestCase):
    def setUp(self) -> None:
        super().setUp()
        self.env_file = self.write_env("API_URL=http://file:9000\n")

    def test_environment_variable_beats_env_file(self) -> None:
        with mock.patch.dict(os.environ, {"API_URL": "http://env:8000"}):
            setting = get_setting("API_URL", "default", self.env_file)

        self.assertEqual(setting, "http://env:8000")

    def test_env_file_beats_default(self) -> None:
        with mock.patch.dict(os.environ):
            os.environ.pop("API_URL", None)
            setting = get_setting("API_URL", "default", self.env_file)

        self.assertEqual(setting, "http://file:9000")

    def test_default_when_unset_and_no_env_file(self) -> None:
        missing_file = self.tmp_path / "missing.env"

        self.assertEqual(get_setting("UNSET_NAME", "default", missing_file), "default")


if __name__ == "__main__":
    unittest.main()
