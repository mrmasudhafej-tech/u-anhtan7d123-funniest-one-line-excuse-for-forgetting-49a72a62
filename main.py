"""Print one excuse for forgetting to reply to a text.

The competition gate reads /output/entry.txt and accepts UTF-8 text of
1 to 200 characters. This program writes exactly one standalone English
sentence there (falling back to a local output/ folder when /output is
not available, e.g. when running on a developer machine).
"""

from pathlib import Path

EXCUSE = (
    "Sorry, I left your text unread as a reminder, then spent three days "
    "keeping that little red badge alive like a houseplant \u2014 watering "
    "it daily with guilt instead of opening it."
)


def validate(text: str) -> str:
    """Enforce the gate locally: one line, 1-200 characters, non-blank."""
    if not text.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError(f"excuse must be 1-200 characters, got {len(text)}")
    return text


def output_path() -> Path:
    """Return the grader path the gate reads."""
    return Path("/output/entry.txt")


def local_path() -> Path:
    """Return a local copy path, handy when running outside the grader."""
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")


def main() -> None:
    excuse = validate(EXCUSE)
    wrote = False
    # Primary: the grader's /output/entry.txt, when that directory exists.
    if Path("/output").is_dir():
        _write(output_path(), excuse)
        wrote = True
    # A local copy too, so a plain run is easy to inspect; never let a
    # read-only checkout sink an entry the grader already received.
    try:
        _write(local_path(), excuse)
        wrote = True
    except OSError:
        if not wrote:
            raise
    print(excuse)


if __name__ == "__main__":
    main()
