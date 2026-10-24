"""Settings from environment variables, falling back to 05-deployment/.env.

Stdlib only, so the homework client can use it without the uv venv. The .env
parser follows `uv run --env-file`, so the file means the same either way;
multi-line values are not supported.
"""

from __future__ import annotations

import os
import re
import warnings
from functools import cache
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[1]
ENV_FILE = PROJECT_DIR / ".env"

_ASSIGNMENT = re.compile(r"\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_.]*)\s*=\s*(.*)")
_VALUE_TOKEN = re.compile(
    r"'(?P<single>[^']*)'"
    r'|"(?P<double>(?:\\.|[^"\\])*)"'
    r"|\\(?P<escaped>.)"
    r"|(?P<bare>[^\s'\"\\]+)"
)
_TRAILING_COMMENT = re.compile(r"\s+(#.*)?")
# Like uv, a bare $NAME takes only letters and digits; ${NAME} takes anything.
_ESCAPE_OR_VARIABLE = re.compile(r"\\(.)|\$\{([^}]*)\}|\$([A-Za-z0-9]+)")


def get_setting(name: str, default: str, env_file: Path = ENV_FILE) -> str:
    """Return the environment variable, else its .env value, else the default."""
    return os.environ.get(name) or read_env_file(env_file).get(name) or default


@cache
def read_env_file(path: Path) -> dict[str, str]:
    """Parse a .env file; like uv, warn and stop at the first malformed line."""
    if not path.exists():
        return {}

    values: dict[str, str] = {}
    lines = path.read_text(encoding="utf-8").splitlines()
    for number, line in enumerate(lines, start=1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        try:
            key, value = _parse_assignment(line, values)
        except ValueError:
            warnings.warn(
                f"Failed to parse {path} at line {number}; ignoring the rest",
                stacklevel=2,
            )
            break
        values[key] = value
    return values


def _parse_assignment(line: str, earlier: dict[str, str]) -> tuple[str, str]:
    match = _ASSIGNMENT.fullmatch(line)
    if match is None:
        raise ValueError(line)
    key, raw_value = match.groups()
    return key, _parse_value(raw_value, earlier)


def _parse_value(raw: str, earlier: dict[str, str]) -> str:
    """'...' is literal; "..." and bare text expand escapes and variables."""
    parts: list[str] = []
    position = 0
    while position < len(raw):
        if _TRAILING_COMMENT.fullmatch(raw, position):
            break
        token = _VALUE_TOKEN.match(raw, position)
        if token is None:
            raise ValueError(raw)
        if token["single"] is not None:
            parts.append(token["single"])
        elif token["double"] is not None:
            parts.append(_expand(token["double"], earlier))
        else:  # bare text or a backslash escape
            parts.append(_expand(token.group(), earlier))
        position = token.end()
    return "".join(parts)


def _expand(text: str, earlier: dict[str, str]) -> str:
    def replace(match: re.Match[str]) -> str:
        escaped, braced, bare = match.groups()
        if escaped is not None:
            return "\n" if escaped == "n" else escaped
        name = braced if braced is not None else bare
        return os.environ.get(name) or earlier.get(name, "")

    return _ESCAPE_OR_VARIABLE.sub(replace, text)
