"""Write the one-line dog-text entry to /output/entry.txt (UTF-8, one line)."""
import os

LINE = 'you left at 8:04 and it is now forever. I barked at the mailman, survived the vacuum, and your left shoe... we need to talk. bring floor chicken'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
