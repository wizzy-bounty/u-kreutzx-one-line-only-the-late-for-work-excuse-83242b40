import os

SETUP = "I was on time until my toddler hid my shoes in the freezer,"
TWIST = "next to the peas she refuses to eat."
LINE = SETUP + " " + TWIST


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
