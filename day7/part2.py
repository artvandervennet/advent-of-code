import sympy as sp

from shared.process_input import process_input

data = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""

data = process_input(7).strip()
target = "X"

lines = [line.split(" ") for line in data.splitlines()]

symbols = {}


def sym(name: str):
    if name not in symbols:
        symbols[name] = sp.Symbol(name)
    return symbols[name]


def build_equations(axis: int):
    equations = []
    for line in lines:
        name = line[0]
        match line[2]:
            case "at":
                # A is at 10606,13707
                value = int(line[3].split(",")[axis])
                equations.append(sp.Eq(sym(name), value))
            case "between":
                # D is between E and B
                equations.append(sp.Eq(2 * sym(name), sym(line[3]) + sym(line[5])))
            case _:
                # C is -91,+60 from D
                offset = int(line[2].split(",")[axis])
                equations.append(sp.Eq(sym(name), sym(line[4]) + offset))
    return equations


coordinates = []
for axis in (0, 1):
    solution = sp.solve(build_equations(axis), dict=True)[0]
    coordinates.append(solution[sym(target)])

print(f"{coordinates[0]},{coordinates[1]}")
