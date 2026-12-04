import pathlib
import sys

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 2 # 0 = no logs, 1 = progress, 2 = full

def log(s, lvl:int=1):
    if lvl<=LOGGING_LEVEL:
        print(s, file=sys.stderr, flush=True)

def process_line(line: str) -> int:
    ...

def main():
    lines: list[str] = []
    with open(THIS_FOLDER / "testinput.txt") as file:
        for line in file:
            lines.append(line)

    total: int = 0
    for line in lines:
        total += process_line(line)
    print(f"Total: {total}")

if __name__ == "__main__":
    main()