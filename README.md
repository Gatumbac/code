# ci-promote-g2 — CaféLibro

CI Workshop — Software Engineering II (ESPOL, 2026).

**CaféLibro** is a small command-line tool a librarian runs from the terminal to
track books, members, and active loans. State lives in a JSON file so the data
persists between runs. The project's real purpose is the **continuous integration
pipeline** built around it: every push and pull request runs the full test suite on a
clean machine, and `main` is protected so nothing merges unless the build is green.

## Features and owners

Each feature lives in its own module under `src/features/` and is owned by one team
member, who builds it on their own branch and merges it through a reviewed pull request.

| # | Feature | Module | Owner |
|---|---------|--------|-------|
| 1 | Register a member (name + unique id) | `src/features/register_member.py` | Nahim Diaz |
| 2 | Loan a book (not if already on loan; max 3 per member) | `src/features/loan_book.py` | Shirley Aragon |
| 3 | Return a book (mark available again) | `src/features/return_book.py` | Gabriel Tumbaco |
| 4 | List the books a member currently holds | `src/features/member_loans.py` | Salvador Muñoz |
| 5 | Report overdue loans (by due date) | `src/features/overdue.py` | Anthony Navarrete |

Library rules: a book is on loan to at most one member at a time, and a member holds
at most three books at once. Breaking a rule raises a clear error.

## Project layout

```
src/
  storage.py            # shared: load/save the JSON state, find_by_id helper
  features/             # one file per feature (see table above)
  menu.py               # interactive terminal menu wiring the features together
tests/                  # one test file per feature
data.json               # shared state (books, members, loans), seeded with sample books
.github/workflows/ci.yml  # GitHub Actions: runs pytest on every push and PR to main
```

## Requirements

- Python 3.12+
- `pip`

## Setup

Clone, create a virtual environment, install dependencies:

```bash
git clone <repo-url>
cd ci-promote-g2

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

pip install -e .                 # install the project (editable)
pip install -r requirements.txt  # install pytest
```

## Run

Start the interactive menu:

```bash
python src/menu.py
```

It loops over numbered options (1–5, plus `0` to exit), prompts for the fields each
action needs, and prints the result or a clear `Error:` message. State is read from and
written back to `data.json` after every change, so it persists across runs. `data.json`
ships seeded with five sample books so loans work immediately.

## Test

```bash
pytest -q
```

The same command runs in CI (`.github/workflows/ci.yml`) on every push and pull request
to `main`. Tests import the feature modules directly (`pythonpath = ["src"]` in
`pyproject.toml`) and operate on in-memory data, so they need no JSON file and stay fast.

## Branch and pull-request workflow

1. Branch off `main`: `git checkout -b feature/<name>`
2. Write the feature and its tests; commit under your own name.
3. Push and open a pull request to `main`. CI runs automatically against the branch.
4. Another member reviews and approves; then merge. `main` stays green because the
   build must pass and a review is required before any merge.
