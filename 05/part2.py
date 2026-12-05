import pathlib
import sys
import itertools

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 2 # 0 = no logs, 1 = progress, 2 = full

def log(s, lvl:int=1):
    if lvl<=LOGGING_LEVEL:
        print(s, file=sys.stderr, flush=True)

def do_op(curr:str, opstr:str) -> str:
    """Does the operation provided on the current value of the screen

    Args:
        curr (str): The current value of the screen
        opstr (str): The operation string

    Returns:
        str: The new value of the screen
    """
    if opstr in list("123456789"):
        if curr == "0":
            return opstr
        else:
            return curr+opstr
    elif opstr.startswith("*"):
        return str(int(curr)*int(opstr[1]))
    elif opstr.startswith("/"):
        return str(int(curr)//int(opstr[1]))
    elif "->" in opstr:
        return curr.replace(opstr[0], opstr[-1])
    elif opstr == "oct":
        return str(oct(int(curr))[2:])
    elif opstr == "bksp":
        if len(curr) == 1:
            return "0"
        else:
            return curr[:-1]


def main():
    buttons = []
    with open(THIS_FOLDER / "input.txt") as file:
        for line in file:
            buttons = line.replace("[", "").replace("]", "").strip().split(" ")
    log(f"{buttons=}")
    possible = set()
    old_possible_len = -1
    currents = {"0"}
    while len(possible) > old_possible_len:
        old_possible_len = len(possible)
        new_possibles = set()
        for current in currents:
            for button in buttons:
                maybe_new = do_op(current, button)
                if len(maybe_new) <= 4:
                    new_possibles.add(maybe_new)
        possible.update(new_possibles)
        currents = new_possibles
    print(f"Sum: {sum([int(p) for p in possible])}")
    

if __name__ == "__main__":
    main()