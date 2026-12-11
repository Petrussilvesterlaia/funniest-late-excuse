"""Write one funny excuse for being late to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late - I left on time, but my neighbor's toddler hid my "
    "shoe and charged me three grapes for its location."
)


def main() -> None:
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= 120, len(line)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
