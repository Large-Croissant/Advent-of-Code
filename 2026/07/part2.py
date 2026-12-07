import pathlib
import sys

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 2 # 0 = no logs, 1 = progress, 2 = full

def log(s, lvl:int=2):
    if lvl<=LOGGING_LEVEL:
        print(s, file=sys.stderr, flush=True)

def mid(coord1:int, coord2:int) -> int:
    """Finds the middle of two coordinate points

    Args:
        coord1 (int): Coordinate 1
        coord2 (int): Coordinate 2

    Returns:
        int: The midpoint
    """
    return (coord1+coord2)/2

def main():
    instructions:list[str] = []
    with open(THIS_FOLDER / "input.txt") as file:
        for line in file:
            instructions.append(line.strip())

    points:dict[str, list[int, int]] = {"SHOVEL":[], "X":[]}
    while len(points["SHOVEL"]) == 0 or len(points["X"]) == 0:
        log(f"{len(points)=}, SHOVEL found: {"yes" if len(points["SHOVEL"]) != 0 else "no"}, X found: {"yes" if len(points["X"]) != 0 else "no"}", 1)
        plen = len(instructions)
        for line in instructions.copy():
            try:
                point, instruction = (p.strip() for p in line.split(" is "))
                if "at" in instruction:
                    points[point] = [int(c) for c in instruction.strip("at ").split(",")]
                elif "from" in instruction:
                    offset, other_point = (i.strip() for i in instruction.split("from"))
                    offset = [int(i) for i in offset.split(",")]
                    points[point] = [points[other_point][0]+offset[0], points[other_point][1]+offset[1]]
                elif "between" in instruction:
                    p1, p2 = instruction.strip("between ").split(" and ")
                    points[point] = [int(mid(points[p1][0], points[p2][0])), int(mid(points[p1][1], points[p2][1]))]
                else:
                    raise ValueError(f"Invalid instruction: {instruction}")
                instructions.remove(line)
            except Exception:
                continue
        if len(instructions) == plen:
            print("Stuck! Remaining instructions:")
            print("\n".join(instructions))
            break
        # AoC Reddit says need a system of equations solver setup
    
    print(f"SHOVEL is at {",".join(str(p) for p in points["SHOVEL"])}")
    print(f"X is at {",".join(str(p) for p in points["X"])}")

if __name__ == "__main__":
    main()