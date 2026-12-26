import os

ENTRY = (
    "Grate frozen butter over two thick sourdough slices, sandwich two "
    "sharp cheddar and one American inside, fry low under a lid 4 minutes "
    "a side till mahogany, then rest 1 minute so the pull sets."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
