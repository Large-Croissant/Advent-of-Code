import pathlib
import sys
from dataclasses import dataclass, field
from collections import deque

THIS_FOLDER = pathlib.Path(__file__).parent
LOGGING_LEVEL = 2 # 0 = no logs, 1 = progress, 2 = full

def log(s, lvl:int=1):
    if lvl<=LOGGING_LEVEL:
        print(s, file=sys.stderr, flush=True)

@dataclass
class Light:
    id:int
    connections:list[Light]=field(default_factory=list)

    def connect(self, other:Light) -> None:
        """Adds a connection between this light and another

        Args:
            other (Light): The other light
        """
        self.connections.append(other)
        other.connections.append(self)

    def __str__(self):
        return f"Light(id={self.id}, connections=[{", ".join(o.id for o in self.connections)}])"

    def __eq__(self, other:Light):
        return self.id == other.id

def main():
    instructions:list[str] = []
    with open(THIS_FOLDER / "testinput.txt") as file:
        for line in file:
            instructions.append(line.strip())
    lights:list[Light] = []
    for i in instructions:
        (left, right) = i.split("-")

        # create any new lights
        pot_lights = [Light(light) for light in right.split(",")]
        pot_lights.append(Light(left))
        lights.extend([light for light in pot_lights if light not in lights])

        # process connections
        for light in right.split(","):
            lights[lights.index(Light(left))].connect(lights[lights.index(Light(light))])
 
    log(f"Lights:\n\t{"\n\t".join(str(l) for l in lights)}")
    

if __name__ == "__main__":
    main()