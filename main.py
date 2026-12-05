"""Write the competition entry text to /output/entry.txt."""

import os
import tempfile
from pathlib import Path
from typing import Final

OUTPUT_DIR: Final[Path] = Path("/output")
OUTPUT_FILENAME: Final[str] = "entry.txt"
DIR_MODE: Final[int] = 0o755
FILE_MODE: Final[int] = 0o644
ENTRY_TEXT: Final[str] = (
    "Apologies for the delay: I finished the project three times last night, "
    "but all three were in codebases I had hallucinated."
)
ENTRY_BYTES: Final[bytes] = ENTRY_TEXT.encode("utf-8")


def write_entry(output_dir: Path = OUTPUT_DIR) -> Path:
    """Create output_dir if needed and atomically write the exact UTF-8 entry."""
    if output_dir.exists() and not output_dir.is_dir():
        raise NotADirectoryError(f"Target output path is not a directory: {output_dir}")

    created_dir = not output_dir.exists()
    output_dir.mkdir(parents=True, exist_ok=True)
    if created_dir:
        os.chmod(output_dir, DIR_MODE)

    target_path = output_dir / OUTPUT_FILENAME

    tmp_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="wb",
            dir=output_dir,
            prefix=".entry.",
            suffix=".tmp",
            delete=False,
        ) as tmp_file:
            tmp_path = Path(tmp_file.name)
            tmp_file.write(ENTRY_BYTES)
            tmp_file.flush()
            os.fsync(tmp_file.fileno())
        os.chmod(tmp_path, FILE_MODE)
        os.replace(tmp_path, target_path)
    except BaseException:
        if tmp_path is not None:
            tmp_path.unlink(missing_ok=True)
        raise

    return target_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
