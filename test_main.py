"""Gate tests: one standalone sentence, 1-200 characters, written to file."""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from main import EXCUSE, local_path, validate


def test_excuse_within_gate():
    assert 1 <= len(EXCUSE) <= 200
    assert EXCUSE.strip()
    assert "\n" not in EXCUSE and "\r" not in EXCUSE
    assert validate(EXCUSE) == EXCUSE


def test_excuse_is_one_sentence():
    # Exactly one sentence-ending full stop, at the end.
    assert EXCUSE.endswith(".")
    assert EXCUSE.count(".") == 1
    assert "?" not in EXCUSE and "!" not in EXCUSE


def test_excuse_is_about_forgetting_to_reply():
    lowered = EXCUSE.lower()
    assert "unread" in lowered
    assert "text" in lowered


def test_validate_rejects_bad_input():
    for bad in ("", "   ", "two\nlines", "x" * 201):
        try:
            validate(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"validate accepted {bad!r}")


def test_running_writes_entry_file():
    here = Path(__file__).resolve().parent
    result = subprocess.run(
        [sys.executable, str(here / "main.py")],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.strip() == EXCUSE
    written = local_path().read_text(encoding="utf-8")
    assert written.strip() == EXCUSE
    assert len(written.strip()) <= 200


if __name__ == "__main__":
    test_excuse_within_gate()
    test_excuse_is_one_sentence()
    test_excuse_is_about_forgetting_to_reply()
    test_validate_rejects_bad_input()
    test_running_writes_entry_file()
    print("all tests passed")
