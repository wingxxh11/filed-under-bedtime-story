import os
import sys

LINE = "Sorry — the chair reclined, the lights dimmed, and Dave read 47 numbers aloud: my body filed it under bedtime story."

def main():
    if "\n" in LINE or "\r" in LINE:
        print("invalid line", file=sys.stderr)
        sys.exit(1)
    try:
        LINE.encode("utf-8")
    except UnicodeEncodeError:
        print("line not utf-8 encodable", file=sys.stderr)
        sys.exit(1)
    n = len(LINE)
    if n < 1 or n > 160:
        print("invalid length", file=sys.stderr)
        sys.exit(1)
    print(n)
    data = (LINE + "\n").encode("utf-8")
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
    except OSError:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(data)
    with open(path, "rb") as f:
        read = f.read()
    if read != data:
        print("verification failed", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
