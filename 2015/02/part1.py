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
    
    total_paper = 0
    for present in presents:
        (l, w, h) = present
        half_sides = [l*w, l*h, w*h]
        total_paper += 2*sum(half_sides) + min(half_sides)
    print(f"Total paper needed: {total_paper} square feet")

if __name__ == "__main__":
    main()