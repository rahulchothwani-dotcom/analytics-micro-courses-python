"""
Exercise 10: File Reader and Writer (Diary)
Creates/opens 'diary.txt', asks the user what they did today, writes the
answer with today's date (bonus), then reads the whole diary back.

Extension (beyond the brief): entries are APPENDED ('a' mode) so earlier
days are kept, a time stamp is added, empty entries are rejected, and the
read-back shows how many entries the diary holds.
"""
from datetime import datetime

FILENAME = "diary.txt"


def write_entry(text, filename=FILENAME):
    """Add one dated entry to the end of the diary file."""
    stamp = datetime.now().strftime("%A %d %B %Y, %H:%M")
    # 'a' creates the file if it does not exist and keeps old entries
    with open(filename, "a", encoding="utf-8") as file:
        file.write(f"--- {stamp} ---\n{text}\n\n")


def read_diary(filename=FILENAME):
    """Return the full contents of the diary file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return ""


def main():
    print("=== My Diary ===")
    entry = input("What did you do today? ").strip()
    while entry == "":
        entry = input("Please write something about your day: ").strip()

    write_entry(entry)
    print(f"\nSaved to {FILENAME}. Here is your diary:\n")

    contents = read_diary()
    print(contents)
    print(f"(Your diary has {contents.count('--- ')} entr{'y' if contents.count('--- ') == 1 else 'ies'}.)")


if __name__ == "__main__":
    main()
