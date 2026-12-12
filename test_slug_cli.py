import subprocess
import sys
from pathlib import Path


CLI_PATH = Path(__file__).with_name("slug_cli.py")


def test_cli_slugs_each_stdin_line():
    result = subprocess.run(
        [sys.executable, str(CLI_PATH)],
        input="Hello, World!\nAnother line\n",
        capture_output=True,
        text=True,
        check=True,
    )

    assert result.stdout == "hello-world\nanother-line\n"
    assert result.stderr == ""


def test_cli_count_flag_prints_input_line_count():
    result = subprocess.run(
        [sys.executable, str(CLI_PATH), "--count"],
        input="First line\nSecond line\n",
        capture_output=True,
        text=True,
        check=True,
    )

    assert result.stdout == "first-line\nsecond-line\nCount: 2\n"
    assert result.stderr == ""
