from pathlib import Path

LINE = "I'm not slow — I'm in a committed relationship with the snooze button, and Mondays are our couples therapy."

def main():
    print(LINE)
    output = Path("output")
    output.mkdir(exist_ok=True)
    (output / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
