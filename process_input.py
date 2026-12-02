import requests
from dotenv import dotenv_values

config = dotenv_values()


def process_input(day):
    response = requests.get(
        f"https://adventofcode.com/2026/day/{day}/input",
        cookies={"session": config["AOC_SESSION"]},
        headers={"User-Agent": "github.com/artvandervennet/advent-of-code"},
    )
    response.raise_for_status()
    return response.text.splitlines()
