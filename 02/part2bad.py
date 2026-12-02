import pathlib
import sys
import itertools

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 1 # 0 = no logs, 1 = progress, 2 = full
ROYGBV_STR = "roygbv"

def log(s, lvl:int=0):
    if lvl<=LOGGING_LEVEL:
        print(s, file=sys.stderr, flush=True)

def calc_dist(prog_str: str) -> int:
    dist = 0
    for l in prog_str:
        curr_index = dist % len(ROYGBV_STR)
        log(f"At {ROYGBV_STR[curr_index]}, going to next {l}")
        possible_moves = ROYGBV_STR[(curr_index+1)%len(ROYGBV_STR):] + ROYGBV_STR[:(curr_index+1)%len(ROYGBV_STR)]
        log(f"{possible_moves=}")
        dist += possible_moves.index(l)+1
        log(f"Traveled {possible_moves.index(l)+1}")
        log(f"Total dist so far: {dist}\n")
    return dist

def main():
    prog_str = ""
    with open(THIS_FOLDER / "input.txt") as file:
        for line in file:
            prog_str = line.strip()
    log("Input read, creating permutations...", 1)
    perms = set(["".join(p) for p in itertools.permutations(prog_str)])
    dists = {}
    log("Perms created, starting perm calculations...", 1)
    for perm in perms:
        dists[perm] = calc_dist(perm)
    log("Perm distances calculated, beginning sort", 1)
    log(f"{dists=}\n")
    sorted_dists = sorted(dists, key=lambda x: dists[x], reverse=True)
    log("Sorted", 1)
    log(f"{sorted_dists=}\n")
    print(f"Longest code: {sorted_dists[0]} (distance = {dists[sorted_dists[0]]})")
    

if __name__ == "__main__":
    main()