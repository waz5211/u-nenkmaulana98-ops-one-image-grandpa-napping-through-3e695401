#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The picture: a grandpa fast asleep in his armchair, a party hat
crooked on his head, while his family freezes mid-surprise-birthday
around him — cake, candles, balloons, and a lot of shushing.
"""

import os


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    if not os.path.isfile(source):
        raise SystemExit(f"missing source image: {source}")

    with open(source, "rb") as fh:
        data = fh.read()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a PNG file")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")

    os.makedirs("/output", exist_ok=True)
    # Write atomically so a partial file is never left behind.
    tmp_path = "/output/.entry.png.tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(data)
    os.replace(tmp_path, "/output/entry.png")
    print(f"wrote /output/entry.png ({len(data)} bytes)")


if __name__ == "__main__":
    main()
