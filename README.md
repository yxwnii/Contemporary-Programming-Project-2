# Student Budget Tracker

A command-line Python program that helps students record income and expenses, set monthly spending limits, and see where their money goes.

## Project Details

| | |
|---|---|
| **Student** | Ajeani Whitely |
| **Student ID** | 2510410 |
| **Course** | CNS1001 Contemporary Programming, Semester 1, 2026 |
| **Institution** | University of Technology, Jamaica (Faculty of Engineering and Computing, School of Computing and Information Technology) |
| **Instructor** | Wayne Thompson |
| **Assessment** | Project 2: Final Programming Project (20 marks) |
| **Working as** | Individual (no group members) |
| **GitHub repository** | https://github.com/yxwnii/Contemporary-Programming-Project-2 |

## Declaration

I declare that:

1. This submission is my own project work, completed with the AI assistance that is fully and honestly described in the **AI Disclosure** section below.
2. I have read, run and understand all of the submitted code, and I can explain any part of it.
3. Any code, ideas or text from other sources are acknowledged. Nothing has been copied from a tutorial or another student.
4. The **Contribution Report** below accurately describes the work.

| Name | Student ID | Signature | Date |
|---|---|---|---|
| Ajeani Whitely | 2510410 |A.Whitely |12/4/26 |

## Problem Statement

Many students receive money in small, irregular amounts (allowance, part-time pay, scholarships) and spend it in small amounts too (food, transport, books). Because the amounts are small, it is easy to lose track of them, and by the end of the month the money is gone with no idea where it went.

I chose this problem because it affects almost every student, and because solving it needs real program logic: storing records, totalling them by category, and comparing them with limits. The intended user is a high school or college student who wants a quick way to record spending and get a warning *before* they overspend, without creating an account or setting up a spreadsheet.

## Program Description

**What it does.** Student Budget Tracker is a menu-driven command-line program. The user records income and expenses, sets a monthly limit for each spending category, and views a monthly summary showing income, expenses, balance and the status of each budget. All data is saved to CSV files, so it is still there the next time the program runs.

**Main features**

- Add income and add expenses (amount, category, description, date)
- Six expense categories: Food, Transport, Books, Entertainment, Bills, Other
- View all transactions, or only one month, sorted by date
- Delete a transaction (with a confirmation step)
- Set a monthly budget limit for each category
- Automatic warning when an expense takes a category to 80% or more of its budget, or over it
- Monthly summary: income, expenses, balance, and spent vs. budget for each category
- Data saved to `transactions.csv` and `budgets.csv`, with a backup made if damaged rows are found

**Overall flow**

1. `main()` loads the saved transactions and budgets from the CSV files.
2. The main menu is shown inside a `while True` loop.
3. The user picks an option (1-7), and each option calls its own function.
4. Each function asks for its inputs through the validation helpers, which keep asking until the input is valid.
5. Changes are saved to the CSV files immediately.
6. The loop continues until the user chooses option 7 (Exit).

## Project Structure

| File | Purpose |
|---|---|
| `project.py` | The program (run this file) |
| `transactions.csv` | Saved income and expenses (sample data included; the program creates it if missing) |
| `budgets.csv` | Saved monthly budget limits (sample data included) |
| `requirements.txt` | Dependency list (no third-party libraries are needed) |
| `run_tests.py` | Helper that replays the test cases below and checks the output |
| `TESTING_LOG.md` | Full output of all test cases, produced by `run_tests.py` |
| `PROPOSAL.md` | The project proposal submitted for approval |
| `PRESENTATION_GUIDE.md` | Demo script and question-and-answer preparation |

`project.py` finds its data files relative to its own location, so no file paths are hard-coded and the program works from any folder.

## Programming Concepts Used

**Functions.** `main()` plus 23 other user-defined functions, grouped by job:

- Input validation: `get_menu_choice`, `get_amount`, `get_date`, `get_month`, `get_description`, `get_category`, `get_yes_no`
- File handling: `parse_transaction_row`, `load_transactions`, `save_transactions`, `load_budgets`, `save_budgets`
- Calculation helpers: `format_money`, `month_total`, `budget_status`, `check_budget`
- Features (one per menu option): `add_transaction`, `print_transactions`, `view_transactions`, `delete_transaction`, `set_budget`, `show_summary`
- Menu: `print_menu`

**Loops.** The main menu runs in a `while True` loop until the user exits. Every validation helper also uses a `while True` loop that repeats until the input is valid. `for` loops print tables, read CSV rows and add up totals.

**Conditionals.** `if / elif / else` selects the menu action, checks input limits (for example `0 < value <= MAX_AMOUNT`), and decides the budget status ("OK", "Near limit", "OVER BUDGET").

**Lists and dictionaries.**

- A **list of dictionaries** holds the transactions, e.g. `{"date": "2026-11-03", "type": "expense", "category": "Food", "description": "Groceries", "amount": 60.0}`.
- A **dictionary** `{category: limit}` holds the budgets.
- A second dictionary `{category: total spent}` is built inside `show_summary` to add up spending per category.
- A **list** of category names (`CATEGORIES`) drives the category menu, and a **tuple** (`TRANSACTION_TYPES`) holds the allowed types.

**Input validation.** Every input goes through a helper that loops until the value is valid:

- Menu choices must be one of the listed options.
- Amounts must be numbers greater than 0 and at most 1,000,000, with at most 2 decimal places. `Decimal` is used to read the text exactly as typed, which also rejects `1e-3`, `nan` and `inf`.
- Dates must match `YYYY-MM-DD`, be real calendar dates, and not be in the future. Pressing Enter uses today's date.
- Months must match `YYYY-MM`.
- Descriptions must not be empty or blank and must be 40 characters or fewer.
- Delete IDs must be whole numbers in range, and confirmations must be y/n.
- Data read back from the CSV files is validated with the same rules (`parse_transaction_row`), in case a file was edited by hand.

**Try/except.**

- `Decimal()` and `datetime.strptime()` are wrapped in `try/except` (`InvalidOperation`, `ValueError`), so typing text instead of a number or date does not crash the program.
- `int()` for the delete ID is wrapped in `try/except ValueError`.
- File reading handles `FileNotFoundError` (first run, no file yet), `OSError`, `UnicodeDecodeError` and `csv.Error`; file writing handles `OSError`.
- Bad rows in a CSV file (`ValueError`, `KeyError`, `TypeError`) are skipped, counted, and backed up to `transactions.csv.bak` so no data is silently lost.
- `main()` catches `EOFError` and `KeyboardInterrupt` (Ctrl+D / Ctrl+C) so the program exits cleanly instead of printing a traceback.

**File handling.** The `csv` module (`DictReader` / `DictWriter`) reads and writes both CSV files, and `pathlib` locates them relative to `project.py`. Data is saved after every change.

## How to Run the Program

**Python version:** Python 3.8 or newer. The program was written for 3.8+ and tested on **Python 3.12.3**.

1. Install Python from https://www.python.org/downloads/ and check it with `python --version` (use `python3` on macOS/Linux if `python` is not found).
2. Download or clone this repository:
   ```
   git clone <repository-link>
   cd <repository-folder>
   ```
3. Check that `project.py` is in the folder. `transactions.csv` and `budgets.csv` hold sample data. Delete them to start with a blank tracker (the program creates them again automatically).
4. Start the program:
   ```
   python project.py
   ```
5. Type a number from 1 to 7 and press Enter. Choose **7** to exit.
6. *(Optional)* Replay all the test cases:
   ```
   python run_tests.py
   ```
   This uses temporary files, so your own data is never touched. Add `--log` to rewrite `TESTING_LOG.md`.

No `pip install` step is needed. See **Required Libraries** below.

## Required Libraries

No third-party libraries are used, so nothing needs to be installed. Only the Python standard library is used:

| Library | Used in | Why |
|---|---|---|
| `csv` | `project.py` | Read and write the CSV files safely (handles commas inside descriptions) |
| `datetime` | `project.py` | Check that dates and months are real, reject future dates, get today's date |
| `decimal` | `project.py` | Read typed amounts exactly, so `1e-3`, `nan`, `inf` and extra decimals are rejected |
| `pathlib` | `project.py` | Build file locations relative to the script (no hard-coded paths) |
| `shutil` | `project.py` | Copy a damaged CSV file to a `.bak` backup before it can be overwritten |
| `builtins`, `contextlib`, `io`, `re`, `subprocess`, `sys`, `tempfile` | `run_tests.py` only | Feed scripted input to the program, capture its output and run it in temporary folders |

## Sample Inputs and Outputs

**Setting a budget, adding income, and adding an expense that triggers a warning:**

```
Choose an option (1-7): 5
--- Set monthly budget ---
  Choose a category number: 1
  Monthly limit for Food: 150
  Budget for Food set to $150.00 per month.
Choose an option (1-7): 1
--- Add income ---
  Amount: 500
  Description: Allowance
  Date (YYYY-MM-DD, Enter for today): 2026-11-01
  Saved: income of $500.00 (Allowance) on 2026-11-01.
Choose an option (1-7): 2
--- Add expense ---
  Amount: 75
  Choose a category number: 1
  Description: Lunch and snacks
  Date (YYYY-MM-DD, Enter for today): 2026-11-06
  Saved: expense of $75.00 (Lunch and snacks) on 2026-11-06.
```

**Viewing transactions and the monthly summary (using the included sample data):**

```
Choose an option (1-7): 3
  Month to show (YYYY-MM, Enter for all):

  ID  Date        Type     Category       Description                                     Amount
  ----------------------------------------------------------------------------------------------
  1   2026-11-01  income   Income         Allowance                                      $500.00
  2   2026-11-03  expense  Food           Groceries                                       $60.00
  3   2026-11-04  expense  Transport      Bus pass                                        $45.00
  4   2026-11-06  expense  Food           Lunch and snacks                                $75.00

Choose an option (1-7): 6
  Month (YYYY-MM, Enter for 2026-12): 2026-11

  Summary for 2026-11
  Income:   $500.00
  Expenses: $180.00
  Balance:  $320.00

  Category              Spent      Budget  Status
  ----------------------------------------------------
  Food                $135.00     $150.00  Near limit
  Transport            $45.00     $200.00  OK
```

**Invalid input being handled:**

```
Choose an option (1-7): 2
--- Add expense ---
  Amount: -5
  Amount must be greater than 0 and at most 1,000,000.
  Amount: abc
  Invalid amount. Please enter a number such as 25 or 12.50.
  Amount: 12.50
```

More output, including every test case, is in `TESTING_LOG.md`.

## Manual Testing and Validation

There are 15 test cases. They include invalid inputs of several kinds (wrong type, out of range, wrong format, damaged file) and boundary or empty values, as marked in the table. The inputs below were replayed with `run_tests.py`, which checks the output automatically (all 15 pass), and the full output of each is pasted in [`TESTING_LOG.md`](TESTING_LOG.md). [Confirm before submitting: I also typed these inputs by hand, and my own screenshots are included below.]

| # | Test Case | Input | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| 1 | Valid menu choice | `3` (no data saved yet) | View option opens and says nothing is recorded | "No transactions recorded yet." | Pass |
| 2 | Invalid menu choice | `9`, `abc`, empty Enter | Error message and menu asked again; no crash | "Invalid choice. Please enter one of: 1, 2, 3, 4, 5, 6, 7" three times | Pass |
| 3 | Invalid amounts | `-5`, `abc`, `0`, `1.234`, `1e-3`, `nan` | Each rejected with a clear message, then `12.50` accepted | "Amount must be greater than 0..." (-5, 0); "Invalid amount..." (abc, nan); "Please use at most 2 decimal places." (1.234, 1e-3); then "Saved: expense of $12.50" | Pass |
| 4 | Empty / blank description *(empty value)* | Enter, then three spaces | Rejected both times, asked again | "Description cannot be empty." twice, then "Pocket money" saved | Pass |
| 5 | Boundary amounts *(boundary value)* | `1000000.01`, `0.01`, `1000000` | 1000000.01 rejected; 0.01 and 1000000 accepted | Limit message for 1000000.01; saved $0.01; saved $1,000,000.00 | Pass |
| 6 | Invalid dates, then empty date | `2026-13-45`, `05/11/2026`, `2099-01-01`, Enter | Bad dates rejected; Enter uses today's date | "Invalid date..." twice; "The date cannot be in the future."; saved with today's date | Pass |
| 7 | Invalid delete ID and confirmation | `abc`, `0`, `99`, then `1`, `maybe`, `y` | Bad IDs and "maybe" rejected; item 1 deleted after `y` | "Please enter a whole number ID."; "ID must be between 1 and 3." twice; "Invalid choice... y, n, yes, no"; "Deleted." | Pass |
| 8 | Near-limit warning | Food budget $100, $50 spent, add $35 | Warning that 85% is used | "! Careful: you have used 85% of your Food budget for 2026-11." | Pass |
| 9 | Over-budget warning | Food budget $100, $85 spent, add $30 | Warning that Food is $15 over | "!! OVER BUDGET: Food is $15.00 over its $100.00 limit for 2026-11." | Pass |
| 10 | Decimal rounding *(boundary: exactly at limit)* | Budget $0.30; add $0.10 then $0.20 | At the limit (100%), **not** over budget | "! Careful: you have used 100%..." and no "OVER BUDGET" | Pass |
| 11 | Data saved between runs | Add "Pens, pencils", exit, restart, view | Saved entry reloaded (comma kept intact) | "Loaded 1 transaction(s)..." and the entry listed correctly | Pass |
| 12 | Invalid month, month with no data, then valid summary | `2026-13`, `2025-01`, `2026-11` | Bad month rejected; empty month reported; Nov totals correct | "Invalid month..."; "No transactions found for 2025-01."; Income $500.00, Expenses $180.00, Balance $320.00 | Pass |
| 13 | Corrupted CSV file | File with 5 bad rows (bad date, amount, type, negative, unknown category) | Bad rows skipped and backed up; good row loads; no crash | "skipped 5 unreadable row(s)"; backup saved; "Loaded 1 transaction(s)" | Pass |
| 14 | Input closed (Ctrl+D) | End of input at the menu | Clean exit, no traceback | "Goodbye! Your data has been saved." | Pass |
| 15 | Run from a different folder | `python <path>/project.py` from another folder | Data found next to `project.py`; nothing written to launch folder | "Loaded 1 transaction(s)..." and no files created elsewhere | Pass |



## Challenges and Lessons Learned

**Challenge 1: validation that looked correct but was not.** The first amount check used `float()`. Testing showed it accepted `1e-3` and silently stored it as `$0.00`, and it accepted `nan` and `inf` as numbers. I switched to `Decimal`, which reads the text exactly as typed, so the program can count the decimal places and reject non-finite values. A related problem was that `0.10 + 0.20` equals `0.30000000000000004` in floating point, which made a budget of exactly $0.30 report "OVER BUDGET". I fixed it by rounding totals to 2 decimals and added test 10 to prove it. The lesson is that validation must be tested with unusual input, not just obviously wrong input, and that money needs careful handling.

**Challenge 2: protecting the user's data.** An early version skipped damaged CSV rows when loading, but the next save then overwrote the file and permanently deleted them. It also read its files from whichever folder the program was launched in, so the same program could show different data depending on where it was started. I fixed this by backing up the original file before skipping rows, validating loaded rows with the same rules as typed input, and building file locations from `Path(__file__)` instead of using the current working folder. The lesson is that handling errors is not enough: the program also has to make sure the error handling does not cause data loss.

[Add your own reflection here in your own words: one thing you personally found difficult or learned while working on or studying this project.]


## Contribution Report

This was an individual project, completed by one student.

| Member | Parts of the project | Functions / files | Other tasks | GitHub commits | Contribution |
|---|---|---|---|---|---|
| Ajeani Whitely (2510410) | [describe what you did, e.g. reviewed and tested all code, set up the repository, documentation, demo] | All of `project.py`, `run_tests.py` and the documentation (see AI Disclosure for what was AI-generated) | [e.g. testing, screenshots, presentation] |  | 100% (individual project) |


