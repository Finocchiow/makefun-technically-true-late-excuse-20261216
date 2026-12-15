import os

LINE = "Sorry, Maya \u2014 I left at 8:41, six minutes away, then paid a locksmith $95 to open my car and find my spare key in the coat I was wearing."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
