import pathlib
import sys

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 2 # 0 = no logs, 1 = progress, 2 = full

def log(s, lvl:int=1):
    if lvl<=LOGGING_LEVEL:
        print(s, file=sys.stderr, flush=True)

def main():
    presents:list[tuple[int,int,int]] = []
    with open(THIS_FOLDER / "input.txt") as file:
        for line in file:
            presents.append((int(d) for d in line.split("x")))
    
    total_ribbon = 0
    for present in presents:
        (l, w, h) = present
        perims = [2*l+2*w, 2*l+2*h, 2*w+2*h]
        total_ribbon += min(perims) + (l*w*h)
    print(f"Total ribbon needed: {total_ribbon} feet")

if __name__ == "__main__":
    main()