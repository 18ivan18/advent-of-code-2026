# bin

Helper scripts for creating, running and submitting Advent of Code solutions.

## Setup

The scripts expect this layout in the repo root:

```
.env              # {"year": 2026, "session": "<adventofcode.com session cookie>"}
.env.sample       # used as a fallback when .env is missing
template/         # copied for each new day (main.py, input.txt, inputExample.txt, README.md)
solutions/        # one directory per day: 01, 02, ...
README.md         # list of solved days, appended to by update_readme.py
```

The `session` value is the `session` cookie from adventofcode.com (browser dev tools → Application → Cookies). Keep `.env` out of git.

Install the dependencies:

```sh
uv venv --python 3.14.0 .venv
uv pip install -r requirements.txt
source .venv/bin/activate
```

Each solution's `main.py` reads the puzzle input from stdin and prints the part 1 answer on the first line and the part 2 answer on the second.

## Day numbers

Most scripts take an optional day as the first argument. Without it they use the **latest day in `solutions/`**.

## Scripts

### `create_day.py [day]`

Creates the day **after** `day`: `solutions/<day+1>/` from `template/`, with the puzzle text in `README.md` and your input in `input.txt`.

```sh
./bin/create_day.py       # create the next day after the latest one
./bin/create_day.py 4     # create day 05
```

Prints `You're all up to date.` when the next puzzle isn't unlocked yet, or (when `day` is given) the directory already exists.

### `run.sh [-d dir] [-i input_file]`

Pipes an input file into `main.py` in a solution directory.

```sh
./bin/run.sh -d solutions/05                      # uses input.txt
./bin/run.sh -d solutions/05 -i inputExample.txt
cd solutions/05 && ../../bin/run.sh -i inputExample.txt
```

Defaults: `-d .` and `-i input.txt`.

### `get_answer.py`

Runs the latest day on `input.txt` and prints the part 1 answer (the first output line). `submit_result.py` uses it to get the answer.

```sh
./bin/get_answer.py
```

### `submit_result.py [day] [level]`

Runs the solution and submits the answer for `level` (1 or 2, default 1), then prints whether it was correct, wrong, already completed, or submitted too soon.

```sh
./bin/submit_result.py          # latest day, part 1
./bin/submit_result.py 5 2      # day 5, part 2
```

### `update_readme.py [day]`

Adds `- [Day N: Title](./solutions/NN)` to the root `README.md`, taking the title from the day's `README.md`. Skips days already listed.

```sh
./bin/update_readme.py
```

### `base.py`

Shared config, imported by the other scripts: repo paths, year, session cookie, day/level from `argv`, and terminal colors.

## Typical day

```sh
./bin/create_day.py                                 # fetch puzzle and input
./bin/run.sh -d solutions/05 -i inputExample.txt    # check against the example
./bin/submit_result.py 5 1                          # submit part 1
./bin/submit_result.py 5 2                          # submit part 2
./bin/update_readme.py 5                            # list it in the root README
```

## Known quirks

- `get_answer.py` defines `-i`, `-d` and `-l` flags, but `base.py` reads `sys.argv[1]` as an integer first, so passing any flag fails. Run it without arguments, or use `run.sh` to see both answers.
- `create_day.py N` creates day `N+1`, not day `N`.
- `create_day.py` strips the last character of the downloaded input (the trailing newline).
