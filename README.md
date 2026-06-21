# Python CLI Personal Finance Ledger

A Python command-line application for tracking personal expenses and generating simple spending summaries.

This repository is designed as a Python CLI portfolio project for backend engineering fundamentals: data persistence, input validation, modular functions, automated tests, and clean Git history.

This project demonstrates:

- Python functions and modules
- Reading from and writing to CSV files
- Basic input validation
- Simple reporting and summaries
- Unit testing with `unittest`
- Git and GitHub portfolio workflow

## Project Structure

```text
.
|-- expense_tracker.py
|-- test_expense_tracker.py
|-- data/
|   `-- expenses.csv
|-- .gitignore
|-- LEARNING_GUIDE.md
`-- README.md
```

## How To Run

From this folder, run:

```bash
python expense_tracker.py
```

On some systems, use:

```bash
py expense_tracker.py
```

## How To Test

```bash
python -m unittest
```

## Features

- Add a new expense with date, category, description, and amount
- View all saved expenses
- See total spending
- See spending grouped by category

## Git Setup

If Git is installed and available from your terminal, initialize the repo with:

```bash
git init
git add .
git commit -m "Create personal finance ledger"
```

Then create a repository on GitHub and follow GitHub's commands to push this project.

If `git` or `python` is not recognized, install them first and make sure both are added to your PATH.

## Learning Roadmap

1. Run the app and add a few expenses.
2. Read `expense_tracker.py` from top to bottom.
3. Change the menu text or add a new category report.
4. Run the tests after every change.
5. Commit each meaningful improvement to Git.
