import re

from shared.process_input import process_input

# data = "[9] [*9] [/2] [1->9] [oct] [bksp]"
data = process_input(5).strip()

data_reformed = re.sub(r"[\[\]]", "", data).split(" ")

data_reformed.insert(0, " ")

print(data_reformed)


def hanlde_buttons(buttons):
    result = 0
    for button in buttons:
        operator = re.sub(r"\d", "", button)
        match operator:
            case "->":
                result = int(str(result).replace(button[0], button[-1]))
            case "oct":
                result = int(oct(result)[2:])
            case "bksp":
                result = int(str(result)[:-1] or 0)
            case "*":
                result *= int(button[-1])
            case "/":
                result //= int(button[-1])
            case _:
                result = int(str(result) + button[-1])

    return result


print(hanlde_buttons(data_reformed))
numbers = {0: "no buttons pressed"}

for button in data_reformed:
    for button2 in data_reformed:
        for button3 in data_reformed:
            result = hanlde_buttons([button, button2, button3])
            if result not in numbers:
                numbers[result] = f"[{button}] [{button2}] [{button3}]"

print(numbers)

for num, st in sorted(numbers.items()):
    print(f"{num}: {st}")
print(sum(numbers.keys()))
