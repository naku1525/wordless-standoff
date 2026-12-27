"""Wordless Standoff: robot vacuum vs. one stubborn sock.

Writes the entry picture to /output/entry.png. The picture was made with an
image model from a prompt written for this bounty (allowed by the rules);
this program simply delivers it, offline and deterministically.
"""

import base64
from pathlib import Path

from image_data import IMAGE_B64

DEST = Path("/output/entry.png")


MAX_BYTES = 1_048_576  # the gate's 1 MiB cap
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def check(data: bytes) -> None:
    """Refuse to deliver anything the gate would reject."""
    if not data.startswith(PNG_MAGIC):
        raise ValueError("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB cap")


def main() -> None:
    data = base64.b64decode(IMAGE_B64)
    check(data)
    DEST.parent.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(data)


if __name__ == "__main__":
    main()
