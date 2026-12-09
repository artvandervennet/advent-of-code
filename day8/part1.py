from shared.process_input import process_input

data = """Seed: abcde
Password start: 60
Password length: 8"""

data = process_input(8).strip()

data = {
    x.split(" ")[-2][:-1].lower(): int(v) if (v := x.split(" ")[-1]).isdigit() else v
    for x in data.splitlines()
}

print(data)

extended_seed = data["seed"]

i = 0
while len(extended_seed) < data["start"] + data["length"]:
    extend_with = extended_seed[i : (i * 2) + 1][::-1]
    extended_seed += extend_with
    i += 1

print(extended_seed)
print(extended_seed[data["start"] - 1 : data["start"] + data["length"] - 1])
