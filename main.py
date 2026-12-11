import os

RATING = "3 stars."
OBSERVATION = "The doorbell rang 214 times this year and not once was it for me,"
BEAT = "yet I still sprint down the hall like this package might finally be a second dog."
LINE = " ".join([RATING, OBSERVATION, BEAT])


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return path


def main():
    assert "\n" not in LINE
    assert len(LINE) <= 199
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(output_dir)
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
