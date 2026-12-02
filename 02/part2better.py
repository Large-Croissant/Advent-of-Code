import pathlib
import sys

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 1 # 0 = no logs, 1 = progress, 2 = full
ROYGBV_STR = "roygbv"

def log(s, lvl:int=2):
    if lvl<=LOGGING_LEVEL:
        print(s, file=sys.stderr, flush=True)

def main():
    with open(THIS_FOLDER / "input.txt") as file:
        for line in file:
            in_prog_str = line.strip()
    # in_prog_str = "rybryb"
    prog_str = ""
    for l in "rvbgyo":
        prog_str += l*in_prog_str.count(l)
    log(f"{prog_str=}", 2)
    dist = 0
    for l in prog_str:
        curr_index = dist % len(ROYGBV_STR)
        possible_moves = ROYGBV_STR[(curr_index+1)%len(ROYGBV_STR):] + ROYGBV_STR[:(curr_index+1)%len(ROYGBV_STR)]
        dist += possible_moves.index(l)+1
    print(f"Total distance: {dist}")

if __name__ == "__main__":
    main()