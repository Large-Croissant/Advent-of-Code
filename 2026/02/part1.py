import pathlib
import sys

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING = True
ROYGBV_STR = "roygbv"

def log(s):
    if LOGGING:
        print(s, file=sys.stderr, flush=True)

def main():
    prog_str = ""
    with open(THIS_FOLDER / "input.txt") as file:
        for line in file:
            prog_str = line.strip()       
    dist = 0
    for l in prog_str:
        curr_index = dist % len(ROYGBV_STR)
        log(f"At {ROYGBV_STR[curr_index]}, going to next {l}")
        possible_moves = ROYGBV_STR[(curr_index+1)%len(ROYGBV_STR):] + ROYGBV_STR[:(curr_index+1)%len(ROYGBV_STR)]
        log(f"{possible_moves=}")
        dist += possible_moves.index(l)+1
        log(f"Traveled {possible_moves.index(l)+1}")
        log(f"Total dist so far: {dist}\n")
    print(f"Total distance: {dist}")

if __name__ == "__main__":
    main()