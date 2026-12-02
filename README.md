# Advent of Code 2026

My solutions to [Advent of Code 2026](https://adventofcode.com/2026), in Python.

Each day has a folder with one script per part:

```
day1/
  part1/unidentified_ids.py
  part2/unidentified_ids.py
```

The puzzle input isn't in the repo. Each script downloads it from adventofcode.com when it runs, using your session cookie.

## Setup

You need Python 3.13.

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Puzzle inputs differ per account, so the scripts need your Advent of Code session cookie. Log in at adventofcode.com, open your browser's developer tools, and copy the value of the `session` cookie. Put it in a `.env` file in the repo root:

```
AOC_SESSION=your-session-cookie
```

`.env` is in `.gitignore`, so the cookie stays out of the repo.

## Running a solution

Run a part as a module from the repo root, so it can import `process_input`:

```sh
python -m day1.part1.unidentified_ids
```

The script prints the answer.
