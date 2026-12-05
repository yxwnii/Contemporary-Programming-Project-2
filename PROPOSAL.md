# Project Proposal: Student Budget Tracker

| | |
|---|---|
| **Student** | Ajeani Whitely (Student ID 2510410), individual project |
| **Course** | CNS1001 Contemporary Programming, University of Technology, Jamaica |
| **Instructor** | Wayne Thompson |
| **Assessment** | Project 2: Final Programming Project (20 marks) |
| **Proposal due** | Tuesday, November 10, 2026 (Google Classroom) |
| **Final submission due** | Friday, December 4, 2026 |
| **Project type** | Budgeting application (command-line, Python) |

## 1. The Problem and Why It Is Worth Solving

Students often receive money in small, irregular amounts (allowance, part-time pay, scholarships) and spend it in small amounts too (food, transport, books). Because each amount is small, it is easy to lose track, and by the end of the month the money is gone with no idea where it went.

Existing solutions do not fit well. Spreadsheets feel like too much effort for a quick daily entry, and most budgeting apps need an account, an internet connection and setup time. A fast, offline program that records every entry and warns the student *before* they overspend would help build good money habits early.

**Intended user:** a high school or college student.

## 2. What the Program Will Do

Student Budget Tracker is a menu-driven, command-line Python program. The user records income and expenses, sets a monthly limit for each spending category, and views a monthly summary. All data is saved to CSV files so it is kept between runs.

### Main Features

1. Add income (amount, description, date)
2. Add an expense (amount, category, description, date)
3. View all transactions, or only one month
4. Delete a transaction (with confirmation)
5. Set a monthly budget limit for each category
6. Automatic warning when spending reaches 80% of a category budget, or goes over it
7. Monthly summary: income, expenses, balance, and spent vs. budget for each category
8. Save and load all data using CSV files

### Inputs

- Menu choice (1-7)
- Amount (number greater than 0, at most 2 decimal places)
- Category (chosen from a numbered list)
- Description (non-empty text, up to 40 characters)
- Date (`YYYY-MM-DD`) and month (`YYYY-MM`)
- Transaction ID to delete, and a y/n confirmation

### Outputs

- Confirmation messages after each action
- A formatted table of transactions
- Budget warnings ("Near limit" / "OVER BUDGET")
- A monthly summary report
- Clear error messages for invalid input
- Saved files: `transactions.csv` and `budgets.csv`

### Scope

| In scope | Out of scope (to keep the project feasible) |
|---|---|
| Single user, one currency | Multiple users or accounts |
| Text menu in the terminal | Graphical interface or web app |
| CSV file storage | Databases or online syncing |
| Monthly budgets by category | Charts, recurring payments, exchange rates |

## 3. Programming Concepts to Be Used

| Requirement | How it will be met |
|---|---|
| `main()` and at least five other functions | `main()` plus more than 20 functions: input helpers, load/save, add, view, delete, budget and summary functions |
| Menu loop | A `while True` menu that runs until the user chooses Exit |
| Conditionals, input and output | Menu selection, range checks, budget status, formatted tables |
| Two or more data structures | A list of dictionaries (transactions), a dictionary (budgets and per-category totals), a list (categories) |
| Validation on every input | Each input has its own helper that repeats until the value is valid |
| Try/except | Handles bad numbers and dates, missing or damaged files, and Ctrl+C / Ctrl+D |
| File handling (optional) | Reading and writing CSV files with the `csv` module |

Only Python standard library modules are needed (`csv`, `datetime`, `decimal`, `pathlib`, `shutil`), so no `requirements.txt` installation is required. File locations are built relative to the script, with no hard-coded paths.

## 4. Member Roles

This is an individual project, so there are no group members. Ajeani Whitely (2510410) is responsible for every part: design, code, testing, documentation and the presentation, and will be able to explain all of the code.

| Area | Responsible | Functions / files |
|---|---|---|
| Menu, input validation, user experience | Ajeani Whitely | `main`, `print_menu`, all `get_*` helpers |
| Data storage and transactions | Ajeani Whitely | `load_*`, `save_*`, `parse_transaction_row`, `add_transaction`, `print_transactions`, `view_transactions`, `delete_transaction` |
| Budgets, reports | Ajeani Whitely | `set_budget`, `check_budget`, `budget_status`, `month_total`, `show_summary` |
| Testing and documentation | Ajeani Whitely | `README.md`, test log, screenshots |

## 5. Plan and Timeline

| Stage | Tasks | Owner |
|---|---|---|
| 1. Proposal | Write and submit this proposal; wait for approval | Ajeani |
| 2. Setup | Create the GitHub repository; decide function names and file format | Ajeani |
| 3. Build | Write the validation helpers, file handling and each feature | Ajeani |
| 4. Integrate | Connect everything in `main()`; fix problems found when running together | Ajeani |
| 5. Test | Run at least five tests (see below); record input, expected output, actual output, result; capture screenshots | Ajeani |
| 6. Document | Write `README.md` (including declaration, AI disclosure and contribution report) | Ajeani |
| 7. Present | Rehearse the demo; practise explaining every function out loud | Ajeani |

## 6. Testing Plan

Manual tests will be run and recorded in a table (input, expected output, actual output, pass/fail), with output pasted or screenshotted. The tests will include:

- A valid menu choice
- **Invalid input:** negative amount, letters instead of a number, impossible date, out-of-range delete ID
- **Boundary / empty values:** empty description, smallest amount (0.01), largest amount and one cent over it
- Saved data being reloaded after restarting the program
- A damaged data file not crashing the program

## 7. Risks

| Risk | How it will be handled |
|---|---|
| Users type unexpected input | Validation helpers plus try/except on every input |
| A data file is damaged or missing | Missing file means a fresh start; damaged rows are skipped and backed up |
| Scope grows too large | Features outside the list in section 2 are left out |

