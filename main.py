import os

HEADLINE = "Crypto Dead at 17; Cause of Death Listed as 'Just a Dip'"
ENTRY_FILENAME = "entry.txt"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, ENTRY_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(HEADLINE + "\n")


if __name__ == "__main__":
    main()
