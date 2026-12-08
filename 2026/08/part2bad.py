import pathlib
import sys

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 2 # 0 = no logs, 1 = progress, 2 = full

def log(s, lvl:int=1):
    if lvl<=LOGGING_LEVEL:
        print(s, file=sys.stderr, flush=True)

def main():
    seed, pw_start, pw_len = None, None, None
    with open(THIS_FOLDER / "input.txt") as file:
        seed = file.readline().strip().split()[-1]
        pw_start = int(file.readline().strip().split()[-1]) + 100000000000000
        pw_len = int(file.readline().strip().split()[-1])
    
    curr_step = 1
    pw_str = seed
    while len(pw_str) < pw_start + pw_len:
        if curr_step % 10000 == 0:
            log(f"Length progress at {len(pw_str)/(pw_start + pw_len):%}", 1)
        pw_str += pw_str[curr_step-1: curr_step-1+curr_step][::-1]
        curr_step += 1
    print(f"Password: {pw_str[pw_start-1:pw_start+pw_len-1]}")

if __name__ == "__main__":
    main()