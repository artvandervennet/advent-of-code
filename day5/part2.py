import re
import sys

from shared.process_input import process_input

sys.setrecursionlimit(20000)

# data = "[9] [*9] [/2] [1->9] [oct] [bksp]"
data = process_input(5).strip()

data_reformed = re.sub(r"[\[\]]", "", data).split(" ")

data_reformed.insert(0, " ")

print(data_reformed)


def hanlde_button(value, button):
    operator = re.sub(r"\d", "", button)
    value_placeholder = value
    match operator:
        case "->":
            value = int(str(value).replace(button[0], button[-1]))
        case "oct":
            value = int(oct(value)[2:])
        case "bksp":
            value = int(str(value)[:-1] or 0)
        case "*":
            value *= int(button[-1])
        case "/":
            value //= int(button[-1])
        case _:
            value = int(str(value) + button[-1])
    if len(str(value)) > 4:
        value = value_placeholder
    return value


numbers = {0: "no buttons pressed"}


def try_buttons(result, buttons):

    for button in buttons:
        new_result = hanlde_button(result, button)

        if new_result not in numbers:
            numbers[new_result] = f"{numbers[result]} [{button}]"
            try_buttons(new_result, buttons)


try_buttons(0, data_reformed)
# print(numbers)

# for num, st in sorted(numbers.items()):
#     print(f"{num}: {st}")
print(sum(numbers.keys()))
