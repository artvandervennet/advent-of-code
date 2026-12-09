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

instructions = {line.split(" ")[0]: line.split(" ")[2:] for line in data.splitlines()}

print(instructions)


def get_coordinate(letter: str, instruction: list[str], known_coordinates: dict):
    match instruction[0]:
        case "at":
            # A is at 10606,13707
            x, y = map(int, instruction[-1].split(","))
            return [x, y]
        case "between":
            # D is between E and B
            letter_1 = instruction[1]
            letter_2 = instruction[3]
            if letter_1 not in known_coordinates or letter_2 not in known_coordinates:
                return

            coords_1 = known_coordinates[letter_1]
            coords_2 = known_coordinates[letter_2]

            x = (coords_1[0] + coords_2[0]) // 2
            y = (coords_1[1] + coords_2[1]) // 2

            return [x, y]

        case _:
            # C is -91,+60 from D

            target_letter = instruction[-1]
            if target_letter not in known_coordinates:
                return

            x_transform, y_transform = instruction[0].split(",")
            target = known_coordinates[target_letter]

            print(f"x_tr: {x_transform}\n y_tr: {y_transform}\n target: {target}")

            return target[0] + int(x_transform), target[1] + int(y_transform)


known_coordinates = {}
while "X" not in known_coordinates:
    new_found = set()
    for letter, instruction in instructions.items():
        coordinates = get_coordinate(letter, instruction, known_coordinates)

        if coordinates:
            new_found.add(letter)
            known_coordinates[letter] = coordinates
    for letter in new_found:
        del instructions[letter]

    print(known_coordinates, instructions)


print(known_coordinates["SHOVEL"])
