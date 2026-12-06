import pathlib
import sys

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 2 # 0 = no logs, 1 = progress, 2 = full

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
        enough_vowels = sum(s.count(v) for v in "aeiou") >= 3
        has_doubles = any(s[l] == s[l+1] for l in range(len(s)-1))
        no_disallowed = not any(no in s for no in ["ab", "cd", "pq", "xy"])
        if enough_vowels and has_doubles and no_disallowed:
            c+=1
    print(f"{c} nice strings")

if __name__ == "__main__":
    main()