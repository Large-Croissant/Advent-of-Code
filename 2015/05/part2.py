import pathlib
import sys

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 1 # 0 = no logs, 1 = progress, 2 = full

def log(s, lvl:int=1):
    if lvl<=LOGGING_LEVEL:
        print(s, file=sys.stderr, flush=True)

def main():
    strs:list[str] = []
    with open(THIS_FOLDER / "input.txt") as file:
        for line in file:
            strs.append(line.strip())
    
    c = 0
    for s in strs:
        pairs = [s[n] + s[n+1] for n in range(len(s)-1)]
        double_pairs = any(s.count(pair) >=2 for pair in pairs)
        repeat_gap = any(s[n] == s[n+2] for n in range(len(s)-2))

        if double_pairs and repeat_gap:
            c += 1
        
        log(f"[{s} is {"nice" if double_pairs and repeat_gap else "naughty"}]", 2)
    
    print(f"{c} nice strings")

if __name__ == "__main__":
    main()