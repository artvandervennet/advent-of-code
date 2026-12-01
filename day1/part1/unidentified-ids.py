import math
import os

import requests
from dotenv import load_dotenv

load_dotenv()

response = requests.get(
    "https://adventofcode.com/2026/day/1/input",
    cookies={"session": os.environ["AOC_SESSION"]},
    headers={"User-Agent": "github.com/artvandervennet/advent-of-code"},
)
response.raise_for_status()
data = response.text.splitlines()

ids = {}

for id in data:
    if id not in ids:
        ids[id] = 0

    ids[id] += 1

top_ids_prod = math.prod(list(map(int, sorted(ids, key=ids.get, reverse=True)[:3])))


print(top_ids_prod)
