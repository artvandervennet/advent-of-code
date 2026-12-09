from math import isqrt

from shared.process_input import process_input

data = """Seed: abcde
Password start: 60
Password length: 8"""

data = process_input(8).strip()

data = {
    x.split(" ")[-2][:-1].lower(): int(v) if (v := x.split(" ")[-1]).isdigit() else v
    for x in data.splitlines()
}

data["start"] += 100000000000000

print(data)

seed = data["seed"]

password = ""

for pos in range(data["start"] - 1, data["start"] + data["length"] - 1):
    while pos >= len(seed):
        step = (isqrt(8 * (pos - len(seed)) + 1) - 1) // 2 + 1
        offset = pos - (len(seed) + (step - 1) * step // 2)
        pos = 2 * step - 2 - offset
    password += seed[pos]

print(password)
