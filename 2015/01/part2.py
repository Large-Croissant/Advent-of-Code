import pathlib
import sys

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 2 # 0 = no logs, 1 = progress, 2 = full

def log(s, lvl:int=1):
    if lvl<=LOGGING_LEVEL:
        print(s, file=sys.stderr, flush=True)

def main():
    pstr = ""
    with open(THIS_FOLDER / "input.txt") as file:
        for line in file:
            pstr = line.strip()

    current_floor = 0
    for i, c in enumerate(pstr):
        current_floor += 1 if c == "(" else -1
        if current_floor == -1:
            print(f"Reached basement on instruction {i+1}")
            break

if __name__ == "__main__":
    main()