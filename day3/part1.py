from shared.process_input import process_input

test_data = """.#..#
.....
.....
.#..#
.....
"""

# data = list(map(list, test_data.splitlines()))
data = list(map(list, process_input(3).splitlines()))

squares = 0
for line_i in range(len(data)):
    for i in range(len(data[line_i])):
        if data[line_i][i] != "#":
            continue

        for next_i in range(i + 1, len(data[line_i])):
            if data[line_i][next_i] != "#":
                continue

            diff = next_i - i
            next_line_i = line_i + diff

            if (
                line_i < next_line_i < len(data)
                and data[next_line_i][i] == "#"
                and data[next_line_i][next_i] == "#"
            ):
                squares += 1


print(squares)
