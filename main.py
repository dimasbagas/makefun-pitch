"""One-Line Pitch: tagline for the bounty-winning agent."""
import os

LINE = "Point me at a bounty: I read the brief, ship the code, pass the checks, collect."


assert 1 <= len(LINE) <= 140, len(LINE)


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
