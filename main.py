"""Write a deterministic note from a neglected houseplant."""

import os
from pathlib import Path


NOTE = "Please leave the fallen leaves where they are; I've sorted them by promise."


def main() -> None:
    if not NOTE.strip() or not 1 <= len(NOTE) <= 200:
        raise ValueError("The note must be nonempty and at most 200 characters.")
    if "\n" in NOTE or "\r" in NOTE or len(NOTE.splitlines()) != 1:
        raise ValueError("The note must occupy exactly one line.")

    if NOTE != NOTE.strip() or not NOTE.isprintable():
        raise ValueError("The note must contain only printable text, without padding.")

    payload = (NOTE + "\n").encode("utf-8")
    if payload.count(b"\n") != 1 or not payload.endswith(b"\n"):
        raise ValueError("The output must contain exactly one newline at the end.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
