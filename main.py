# Funniest excuse your alarm clock gave — one-line entry
import os

LINE = "I rang at 7; you hit snooze nine times and threw me in a sock drawer — so don't say I overslept when I'm the one who got put to bed."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
