# Learning Guide

Use this project to learn Python by making small, visible improvements.

## Step 1: Run The Program

Install Python first if it is not already installed.

Then run:

```bash
python expense_tracker.py
```

If Windows uses the Python launcher:

```bash
py expense_tracker.py
```

Try adding these expenses:

```text
2026-06-21, Food, Lunch, 12.50
2026-06-21, Travel, Bus ticket, 2.75
2026-06-22, Food, Coffee, 4.25
```

## Step 2: Learn The Code

Read `expense_tracker.py` in this order:

1. `DATA_FILE` and `FIELDNAMES`
2. `ensure_data_file`
3. `read_expenses`
4. `save_expense`
5. `calculate_total`
6. `group_by_category`
7. `main`

The most important idea is that the app is split into small functions. Each function has one clear job.

## Step 3: Practice Changes

Try these beginner improvements:

1. Add a monthly spending summary.
2. Reject blank categories.
3. Reject dates that are not in `YYYY-MM-DD` format.
4. Add an option to delete an expense.
5. Add a budget limit and warn when total spending is too high.

After each change, run:

```bash
python -m unittest
```

## Step 4: Use Git

Install Git if needed, then run:

```bash
git init
git add .
git commit -m "Create expense tracker project"
```

After every useful improvement:

```bash
git add .
git commit -m "Describe what changed"
```

Good commits make your portfolio stronger because they show how your project grew over time.

## Step 5: Portfolio Ideas

Once the basic app works, improve the README with:

- A short project description
- Screenshots of the app running in the terminal
- A list of features
- What you learned
- What you want to add next

