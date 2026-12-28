import os
from pathlib import Path

LINE = (
    "Sorry — my brain marked you 'replied' hours ago and closed the tab; "
    "my thumbs just found the appeal form."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
