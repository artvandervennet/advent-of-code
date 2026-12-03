from shared.process_input import process_input

test_data = """#######
#######
#######
#######
#######
#######
#######
"""

# data = list(map(list, test_data.splitlines()))
data = list(map(list, process_input(3).splitlines()))

squares = 0
for y in range(len(data)):
    line = data[y]

    for x in range(len(line)):
        if line[x] != "#":
            continue
        for next_y in range(y, len(data)):
            next_line = data[next_y]
            for next_x in range(x + 1, len(next_line)):
                if next_line[next_x] != "#":
                    continue

                diff_x = next_x - x  # 3
                diff_y = y - next_y  # -1

                # otherwise it will be -1 in some cases so it will get the back of the array
                if abs(diff_y) > x or abs(diff_y) > next_x:
                    continue

                try:
                    third_point = data[y + diff_x][x + diff_y]
                    fourth_fourth = data[next_y + diff_x][next_x + diff_y]
                except IndexError:
                    continue

                if third_point == "#" and fourth_fourth == "#":
                    squares += 1
                    print(f"""
square {squares}: 
    point 1: {[x, y]}
    point 2: {[next_x, next_y]}
    point 3: {[y + diff_x, x + diff_y]}
    pooint 4: {[next_y + diff_x, next_x + diff_y]}
""")


print(squares)
