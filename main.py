"""make.fun entrypoint — deliver the composed ledger page to the grader."""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DEST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DEST = os.path.join(DEST_DIR, "entry.png")


def main():
    if not os.path.exists(SRC):
        raise SystemExit(f"entry asset not found: {SRC}")
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copy(SRC, DEST)
    size = os.path.getsize(DEST)
    print(f"entry.png delivered: {size} bytes")


if __name__ == "__main__":
    main()
