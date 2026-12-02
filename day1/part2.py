import math

from shared.process_input import process_input

data = process_input(1).splitlines()

ids = {}

for id in data:
    if id not in ids:
        ids[id] = 0

    ids[id] += 1

lowest_ids_prod = math.prod(list(map(int, sorted(ids, key=ids.get)[:3])))


print(lowest_ids_prod)
