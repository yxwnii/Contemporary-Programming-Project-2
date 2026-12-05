# Presentation 



## 1. Suggested running order (about 6-8 minutes)

| Time | Part | What to say |
|---|---|---|
| 0:00 | The problem | Students get small, irregular amounts of money and lose track of where it goes. My program records every entry and warns before overspending. |
| 1:00 | Features | Add income / expense, view, delete, set monthly budgets, warnings, monthly summary, saved to CSV. |
| 2:00 | Live demo | Follow the script in section 2. |
| 4:30 | How it works | Data structures, validation, try/except, file handling (section 3). |
| 6:00 | Testing and lessons | 15 tests, including the `1e-3` and rounding bugs that testing found. Mention the AI assistance honestly (see the AI Disclosure in the README). |
| 7:00 | Questions | Any member may be asked about any part of the code. |

**Working alone:** you present every part yourself, so practise the whole script out loud. You must be able to answer questions about any function in the file.

## 2. Demo script (rehearsed; it works exactly like this)

Before you start, make sure `transactions.csv` and `budgets.csv` contain the sample data (in Git: `git checkout -- transactions.csv budgets.csv`). Then run `python project.py` and type:

| Step | Type | What to point out |
|---|---|---|
| 1 | *(program starts)* | "Loaded 4 transaction(s) and 2 budget(s)." The data was loaded from the CSV files. |
| 2 | `3`, then Enter | The transaction table, sorted by date. The ID column is what delete uses. |
| 3 | `6`, then `2026-11` | Income $500, Expenses $180, Balance $320. Food is **Near limit** (90% of $150). |
| 4 | `2` | Add an expense. |
| 5 | `abc`, then `-5` | Show both being rejected with clear messages. The program does not crash. |
| 6 | `40`, `1`, `Dinner`, `2026-11-08` | Saved, then **"OVER BUDGET: Food is $25.00 over"**. This is `check_budget` running. |
| 7 | `4`, then `5`, then `y` | Delete the Dinner entry (ID 5) after confirmation. |
| 8 | `7` | Clean exit. Restart with `python project.py` to show the data is still there. |

The delete step puts the sample data back exactly as it was, so you can run the demo again.

## 3. Code tour (open `project.py` and walk through in this order)

1. **Top of file.** Constants. `BASE_DIR = Path(__file__).resolve().parent` is how the files are found next to the script instead of using a fixed path.
2. **`main()`.** Loads data, then the `while True` menu loop. `if / elif` calls the function for each option. `except (EOFError, KeyboardInterrupt)` makes Ctrl+C / Ctrl+D exit cleanly.
3. **`get_amount()`.** The best example of validation. It loops until valid, uses `try/except InvalidOperation`, then three separate checks.
4. **`add_transaction()`.** Collects inputs through helpers, appends a dictionary to the list, saves, then calls `check_budget`.
5. **`show_summary()`.** Builds a dictionary `{category: total}` with `spending.get(category, 0) + amount`, then prints the table.
6. **`load_transactions()` and `parse_transaction_row()`.** Reading the CSV safely: bad rows are skipped and backed up.

## 4. Questions you may be asked (and answers that match my code)

**Why a list of dictionaries for transactions?** Each transaction has several named fields (date, type, category, description, amount). A dictionary keeps them labelled, and a list keeps them in order and lets us loop, filter and delete by position.

**Why a dictionary for budgets?** I look up a limit by category name (`budgets["Food"]`). That is exactly what a dictionary is for, and it is fast and readable.

**How do you stop the program crashing on bad input?** Two layers. Every input is read by a helper with a `while True` loop that only returns a valid value. Conversions that can fail (`Decimal()`, `strptime()`, `int()`) are inside `try/except`. File problems are caught as well (`FileNotFoundError`, `OSError`).

**What happens if the user types letters for an amount?** `Decimal("abc")` raises `InvalidOperation`. I catch it, print "Invalid amount...", and the `while` loop asks again.

**Why `Decimal` instead of `float`?** `float("1e-3")` is accepted and rounds to 0.00, and `float("nan")` is accepted too. `Decimal` lets me count the decimal places and check `is_finite()`. I store the final value as a float and round totals to 2 decimals.

**Why do you round totals?** In floating point `0.1 + 0.2` is `0.30000000000000004`, which is greater than `0.3`, so a budget of exactly $0.30 would wrongly show "over budget". Rounding fixes this (test 10).

**How does the 80% warning work?** `budget_status(spent, limit)` returns "OVER BUDGET" if spent is more than the limit, "Near limit" if spent is at least 80% of the limit, otherwise "OK". Both `check_budget` and `show_summary` use it.

**What does `if __name__ == "__main__":` do?** It runs `main()` only when the file is run directly, not when another file imports it. `run_tests.py` imports `project.py` without starting the menu.

**Why is the data not lost when you close the program?** I call `save_transactions()` straight after every change, and `load_transactions()` reads the file at start-up.

**What if someone edits the CSV and breaks it?** `parse_transaction_row()` checks every row with the same rules as typed input. Bad rows are skipped, counted, and the original file is copied to `transactions.csv.bak` before it can be overwritten.

**Why does the file path use `Path(__file__)`?** So it works from any folder. Without it, Python would look for the CSV in whatever folder the user happened to start the program from.

**How did you test it?** 15 test cases: valid input, several kinds of invalid input, boundary and empty values, restart persistence, and a damaged file. Inputs, expected output, actual output and results are in the README, and the full output is in `TESTING_LOG.md`. `run_tests.py` replays them.



## 5. Practice checklist

- [ ] I can run the program and the demo without help.
- [ ] I can explain what each of the 24 functions does in one sentence.
- [ ] I can trace what happens, line by line, when the user types `abc` as an amount.
- [ ] I can explain the difference between `print_transactions` and `view_transactions`.
- [ ] I can change something small live (for example, add a seventh category to `CATEGORIES`, or change `WARNING_THRESHOLD` to `0.9`) and say what will change.
- [ ] I can say what I contributed and what the AI contributed.
