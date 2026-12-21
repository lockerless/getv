"""Tests for getv CLI --version output."""

import subprocess
import sys

from getv import __version__


def test_cli_version_matches_package_version() -> None:
    """Verify `python -m getv --version` reports the package __version__."""
    result = subprocess.run(
        [sys.executable, "-m", "getv", "--version"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0
    assert __version__ in result.stdout
