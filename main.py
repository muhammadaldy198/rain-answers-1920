import os

# Umbrella contingency, different cluster from taxi adoption:
# the prayer chain made the rain too personal,
# and the church ladies now pray for umbrellas by name.
LINE = (
    "I left because Grandma put me in the prayer chain and the "
    "rain started answering."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError("line length out of range")
    if "prayer chain" not in LINE or "rain" not in LINE:
        raise ValueError("the answering rain is the joke")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
