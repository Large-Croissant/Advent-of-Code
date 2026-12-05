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
            init_prog = list(line.strip())
    dist = 0
    new_prog = []
    while len(init_prog) > 0:
        curr_index = dist % len(ROYGBV_STR)
        possible_moves = ROYGBV_STR[(curr_index+1)%len(ROYGBV_STR):] + ROYGBV_STR[:(curr_index+1)%len(ROYGBV_STR)]
        log(f"{possible_moves=}", 2)
        for mv in possible_moves[::-1]:
            try:
                log(f"Trying {mv}..", 2)
                init_prog.remove(mv)
                dist += possible_moves.index(mv)+1
                new_prog.append(mv)
                log(f"{mv} removed from init_prog", 2)
                log(f"{dist=}\n", 2)
                break
            except:
                log(f"No {mv} left...", 2)
                pass
    print(f"Final program: {"".join(m for m in new_prog)}")
    print(f"Distance: {dist}")

if __name__ == "__main__":
    main()