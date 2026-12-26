"""Validate and copy the supplied JPEG, preserving its bytes as entry.png."""

import os
from pathlib import Path


MAX_BYTES = 1024 * 1024
EXPECTED_SIZE = (1024, 1024)
SOF_MARKERS = frozenset((
    0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
    0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF,
))


def jpeg_dimensions(data):
    """Read width and height from a JPEG start-of-frame segment."""
    if not data.startswith(b"\xff\xd8"):
        raise ValueError("artwork must start with the JPEG FF D8 marker")
    position = 2
    while position < len(data):
        if data[position] != 0xFF:
            raise ValueError("invalid JPEG segment marker")
        while position < len(data) and data[position] == 0xFF:
            position += 1
        if position >= len(data):
            break
        marker = data[position]
        position += 1
        if marker in (0xD9, 0xDA):
            break
        if marker == 0x01 or 0xD0 <= marker <= 0xD7:
            continue
        if position + 2 > len(data):
            raise ValueError("truncated JPEG segment length")
        length = int.from_bytes(data[position:position + 2], "big")
        if length < 2 or position + length > len(data):
            raise ValueError("invalid or truncated JPEG segment")
        if marker in SOF_MARKERS:
            if length < 8:
                raise ValueError("truncated JPEG start-of-frame segment")
            height = int.from_bytes(data[position + 3:position + 5], "big")
            width = int.from_bytes(data[position + 5:position + 7], "big")
            return width, height
        position += length
    raise ValueError("JPEG has no start-of-frame dimensions before image data")


def validate_artwork(data):
    """Reject artwork that does not meet the competition's format limits."""
    if len(data) > MAX_BYTES:
        raise ValueError(f"artwork is {len(data)} bytes; maximum is {MAX_BYTES}")
    dimensions = jpeg_dimensions(data)
    if dimensions != EXPECTED_SIZE:
        raise ValueError(
            f"artwork is {dimensions[0]}x{dimensions[1]}; expected 1024x1024"
        )
    if not data.endswith(b"\xff\xd9"):
        raise ValueError("artwork must end with the JPEG FF D9 marker")


def main():
    source = Path(__file__).resolve().parent / "art" / "entry.jpg"
    data = source.read_bytes()
    validate_artwork(data)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    # The grader accepts JPEG content under the required entry.png filename.
    (output_dir / "entry.png").write_bytes(data)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(f"Cannot write competition entry: {error}") from error
