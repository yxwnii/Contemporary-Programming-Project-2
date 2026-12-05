# Testing Log (output of run_tests.py)

Each block is the real program output for the inputs shown. Typed input appears after each prompt. Menu text and the category list are hidden to keep the log short.

Python 3.12.3; "today" in this run was 2026-12-05.


## T1 - Valid menu choice

Input: `3`

```
Loaded 0 transaction(s) and 0 budget(s).
Choose an option (1-7): 3
--- View transactions ---
  No transactions recorded yet.
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T2 - Invalid menu choices

Input: `9, abc, (empty)`

```
Loaded 0 transaction(s) and 0 budget(s).
Choose an option (1-7): 9
  Invalid choice. Please enter one of: 1, 2, 3, 4, 5, 6, 7
Choose an option (1-7): abc
  Invalid choice. Please enter one of: 1, 2, 3, 4, 5, 6, 7
Choose an option (1-7): 
  Invalid choice. Please enter one of: 1, 2, 3, 4, 5, 6, 7
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T3 - Invalid amounts

Input: `-5, abc, 0, 1.234, 1e-3, nan`

```
Loaded 0 transaction(s) and 0 budget(s).
Choose an option (1-7): 2
--- Add expense ---
  Amount: -5
  Amount must be greater than 0 and at most 1,000,000.
  Amount: abc
  Invalid amount. Please enter a number such as 25 or 12.50.
  Amount: 0
  Amount must be greater than 0 and at most 1,000,000.
  Amount: 1.234
  Please use at most 2 decimal places.
  Amount: 1e-3
  Please use at most 2 decimal places.
  Amount: nan
  Invalid amount. Please enter a number such as 25 or 12.50.
  Amount: 12.50
  Choose a category number: 1
  Description: Lunch
  Date (YYYY-MM-DD, Enter for today): 2026-11-05
  Saved: expense of $12.50 (Lunch) on 2026-11-05.
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T4 - Empty / blank description

Input: `(empty), (3 spaces)`

```
Loaded 0 transaction(s) and 0 budget(s).
Choose an option (1-7): 1
--- Add income ---
  Amount: 500
  Description: 
  Description cannot be empty.
  Description:    
  Description cannot be empty.
  Description: Pocket money
  Date (YYYY-MM-DD, Enter for today): 2026-11-01
  Saved: income of $500.00 (Pocket money) on 2026-11-01.
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T5 - Boundary amounts

Input: `1000000.01, 0.01, 1000000`

```
Loaded 0 transaction(s) and 0 budget(s).
Choose an option (1-7): 2
--- Add expense ---
  Amount: 1000000.01
  Amount must be greater than 0 and at most 1,000,000.
  Amount: 0.01
  Choose a category number: 6
  Description: Pen
  Date (YYYY-MM-DD, Enter for today): 2026-11-02
  Saved: expense of $0.01 (Pen) on 2026-11-02.
Choose an option (1-7): 1
--- Add income ---
  Amount: 1000000
  Description: Scholarship
  Date (YYYY-MM-DD, Enter for today): 2026-11-03
  Saved: income of $1,000,000.00 (Scholarship) on 2026-11-03.
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T6 - Invalid dates, then empty date

Input: `2026-13-45, 05/11/2026, 2099-01-01, (empty)`

```
Loaded 0 transaction(s) and 0 budget(s).
Choose an option (1-7): 2
--- Add expense ---
  Amount: 3
  Choose a category number: 1
  Description: Bus
  Date (YYYY-MM-DD, Enter for today): 2026-13-45
  Invalid date. Use the format YYYY-MM-DD (e.g. 2026-11-05).
  Date (YYYY-MM-DD, Enter for today): 05/11/2026
  Invalid date. Use the format YYYY-MM-DD (e.g. 2026-11-05).
  Date (YYYY-MM-DD, Enter for today): 2099-01-01
  The date cannot be in the future.
  Date (YYYY-MM-DD, Enter for today): 
  Saved: expense of $3.00 (Bus) on 2026-12-05.
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T7 - Invalid delete ID and confirmation

Input: `abc, 0, 99, then 1, maybe, y`

```
Loaded 3 transaction(s) and 0 budget(s).
Choose an option (1-7): 4
--- Delete transaction ---
  ID  Date        Type     Category       Description                                     Amount
  ----------------------------------------------------------------------------------------------
  1   2026-11-02  expense  Other          Pen                                              $0.01
  2   2026-11-03  income   Income         Scholarship                               $1,000,000.00
  3   2026-11-05  expense  Food           Bus snack                                        $3.00
  ID to delete (Enter to cancel): abc
  Please enter a whole number ID.
  ID to delete (Enter to cancel): 0
  ID must be between 1 and 3.
  ID to delete (Enter to cancel): 99
  ID must be between 1 and 3.
  ID to delete (Enter to cancel): 1
  Delete 'Pen' ($0.01)? (y/n): maybe
  Invalid choice. Please enter one of: y, n, yes, no
  Delete 'Pen' ($0.01)? (y/n): y
  Deleted.
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T8 - Near-limit warning (85% of budget)

Input: `Food budget $100, $50 spent, add $35`

```
Loaded 1 transaction(s) and 1 budget(s).
Choose an option (1-7): 2
--- Add expense ---
  Amount: 35
  Choose a category number: 1
  Description: Snacks
  Date (YYYY-MM-DD, Enter for today): 2026-11-05
  Saved: expense of $35.00 (Snacks) on 2026-11-05.
  ! Careful: you have used 85% of your Food budget for 2026-11.
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T9 - Over-budget warning

Input: `Food budget $100, $85 spent, add $30`

```
Loaded 1 transaction(s) and 1 budget(s).
Choose an option (1-7): 2
--- Add expense ---
  Amount: 30
  Choose a category number: 1
  Description: Snacks
  Date (YYYY-MM-DD, Enter for today): 2026-11-05
  Saved: expense of $30.00 (Snacks) on 2026-11-05.
  !! OVER BUDGET: Food is $15.00 over its $100.00 limit for 2026-11.
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T10 - Decimal rounding (0.10 + 0.20 vs 0.30 budget)

Input: `0.10 then 0.20 with a 0.30 budget`

```
Loaded 0 transaction(s) and 1 budget(s).
Choose an option (1-7): 2
--- Add expense ---
  Amount: 0.10
  Choose a category number: 1
  Description: Gum
  Date (YYYY-MM-DD, Enter for today): 2026-11-01
  Saved: expense of $0.10 (Gum) on 2026-11-01.
Choose an option (1-7): 2
--- Add expense ---
  Amount: 0.20
  Choose a category number: 1
  Description: Mint
  Date (YYYY-MM-DD, Enter for today): 2026-11-02
  Saved: expense of $0.20 (Mint) on 2026-11-02.
  ! Careful: you have used 100% of your Food budget for 2026-11.
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T11 - Data saved between runs (and comma in text)

Input: `Add 'Pens, pencils', exit, restart, view`

```
[program run 1]
Loaded 0 transaction(s) and 0 budget(s).
Choose an option (1-7): 2
--- Add expense ---
  Amount: 4.50
  Choose a category number: 6
  Description: Pens, pencils
  Date (YYYY-MM-DD, Enter for today): 2026-11-02
  Saved: expense of $4.50 (Pens, pencils) on 2026-11-02.
Choose an option (1-7): 7
Goodbye! Your data has been saved.
[program run 2]
Loaded 1 transaction(s) and 0 budget(s).
Choose an option (1-7): 3
--- View transactions ---
  Month to show (YYYY-MM, Enter for all): 
  ID  Date        Type     Category       Description                                     Amount
  ----------------------------------------------------------------------------------------------
  1   2026-11-02  expense  Other          Pens, pencils                                    $4.50
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T12 - Summary: invalid month, then month with no data

Input: `2026-13, 2025-01, then 2026-11`

```
Loaded 4 transaction(s) and 2 budget(s).
Choose an option (1-7): 6
--- Monthly summary ---
  Month (YYYY-MM, Enter for 2026-12): 2026-13
  Invalid month. Use the format YYYY-MM (e.g. 2026-11).
  Month (YYYY-MM, Enter for 2026-12): 2025-01
  No transactions found for 2025-01.
Choose an option (1-7): 6
--- Monthly summary ---
  Month (YYYY-MM, Enter for 2026-12): 2026-11
  Summary for 2026-11
  Income:   $500.00
  Expenses: $180.00
  Balance:  $320.00
  Category              Spent      Budget  Status
  ----------------------------------------------------
  Food                $135.00     $150.00  Near limit
  Transport            $45.00     $200.00  OK
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T13 - Corrupted CSV rows

Input: `(file with 5 bad rows)`

```
Note: skipped 5 unreadable row(s) in transactions.csv.
      A backup of the original was saved as transactions.csv.bak.
Loaded 1 transaction(s) and 0 budget(s).
Choose an option (1-7): 3
--- View transactions ---
  Month to show (YYYY-MM, Enter for all): 
  ID  Date        Type     Category       Description                                     Amount
  ----------------------------------------------------------------------------------------------
  1   2026-11-01  income   Income         Allowance                                      $200.00
Choose an option (1-7): 7
Goodbye! Your data has been saved.
```

Result: **PASS**

## T14 - Input closed (Ctrl+D) does not crash

Input: `(end of input)`

```
Loaded 0 transaction(s) and 0 budget(s).
Choose an option (1-7): 3
--- View transactions ---
  No transactions recorded yet.
Goodbye! Your data has been saved.
```

Result: **PASS**

## T15 - Run from a different folder

Input: `python <path>/project.py (cwd elsewhere)`

```
Loaded 1 transaction(s) and 0 budget(s).
Choose an option (1-7): 
--- View transactions ---
  Month to show (YYYY-MM, Enter for all): 
  ID  Date        Type     Category       Description                                     Amount
  ----------------------------------------------------------------------------------------------
  1   2026-11-03  expense  Food           Lunch                                            $8.00
Choose an option (1-7): Goodbye! Your data has been saved.
```

Result: **PASS**
