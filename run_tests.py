"""
run_tests.py - replays the manual test cases for the Student Budget Tracker
==========================================================================

This helper feeds the SAME inputs you would type by hand into project.py,
shows the program's output exactly as it would appear on screen, and checks it
against the expected output. It is meant to make the evidence in the README
reproducible. You should still run the program yourself and take screenshots.

Every test runs inside a temporary folder, so your real transactions.csv and
budgets.csv are never touched.

Usage (from the project folder):
    python run_tests.py            # print every test and a results table
    python run_tests.py --log      # also write the output to TESTING_LOG.md
"""

import builtins
import contextlib
import io
import re
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path

import project

HERE = Path(__file__).resolve().parent
TODAY = date.today().strftime("%Y-%m-%d")

TX_HEADER = "date,type,category,description,amount\n"
BUDGET_HEADER = "category,limit\n"

# Lines that only repeat the menu / category list. They are hidden in the
# printed transcript (not in the checks) to keep the log readable.
NOISE = re.compile(r"^\s*$|^=====|^  [1-7]\. |^    [1-6]\. |^  Categories:$")

# ----------------------------------------------------------------------
# Test definitions
#   files   : files to create in the temporary folder before the test
#   runs    : one list of typed inputs per program run (two runs = restart)
#   expect  : (text, count) pairs; `text` must appear exactly `count` times
#   summary : plain-English expected output, used in the results table
# ----------------------------------------------------------------------
TESTS = [
    {
        "name": "Valid menu choice",
        "files": {},
        "runs": [["3", "7"]],
        "typed": "3",
        "summary": "View option opens; says nothing is recorded yet",
        "expect": [("No transactions recorded yet.", 1), ("Goodbye!", 1)],
    },
    {
        "name": "Invalid menu choices",
        "files": {},
        "runs": [["9", "abc", "", "7"]],
        "typed": "9, abc, (empty)",
        "summary": "Error message each time; menu asked again; no crash",
        "expect": [("Invalid choice. Please enter one of: 1, 2, 3, 4, 5, 6, 7", 3),
                   ("Traceback", 0)],
    },
    {
        "name": "Invalid amounts",
        "files": {},
        "runs": [["2", "-5", "abc", "0", "1.234", "1e-3", "nan", "12.50",
                  "1", "Lunch", "2026-11-05", "7"]],
        "typed": "-5, abc, 0, 1.234, 1e-3, nan",
        "summary": "Each one rejected with a clear message; then 12.50 accepted",
        "expect": [("Amount must be greater than 0 and at most 1,000,000.", 2),
                   ("Invalid amount. Please enter a number such as 25 or 12.50.", 2),
                   ("Please use at most 2 decimal places.", 2),
                   ("Saved: expense of $12.50 (Lunch) on 2026-11-05.", 1)],
    },
    {
        "name": "Empty / blank description",
        "files": {},
        "runs": [["1", "500", "", "   ", "Pocket money", "2026-11-01", "7"]],
        "typed": "(empty), (3 spaces)",
        "summary": "Rejected both times; asked again; then accepted",
        "expect": [("Description cannot be empty.", 2),
                   ("Saved: income of $500.00 (Pocket money) on 2026-11-01.", 1)],
    },
    {
        "name": "Boundary amounts",
        "files": {},
        "runs": [["2", "1000000.01", "0.01", "6", "Pen", "2026-11-02",
                  "1", "1000000", "Scholarship", "2026-11-03", "7"]],
        "typed": "1000000.01, 0.01, 1000000",
        "summary": "1000000.01 rejected; 0.01 and 1000000 accepted",
        "expect": [("Amount must be greater than 0 and at most 1,000,000.", 1),
                   ("Saved: expense of $0.01 (Pen) on 2026-11-02.", 1),
                   ("Saved: income of $1,000,000.00 (Scholarship) on 2026-11-03.", 1)],
    },
    {
        "name": "Invalid dates, then empty date",
        "files": {},
        "runs": [["2", "3", "1", "Bus", "2026-13-45", "05/11/2026", "2099-01-01", "", "7"]],
        "typed": "2026-13-45, 05/11/2026, 2099-01-01, (empty)",
        "summary": "Each bad date rejected; empty date uses today's date",
        "expect": [("Invalid date. Use the format YYYY-MM-DD", 2),
                   ("The date cannot be in the future.", 1),
                   (f"Saved: expense of $3.00 (Bus) on {TODAY}.", 1)],
    },
    {
        "name": "Invalid delete ID and confirmation",
        "files": {"transactions.csv": TX_HEADER
                  + "2026-11-02,expense,Other,Pen,0.01\n"
                  + "2026-11-03,income,Income,Scholarship,1000000.00\n"
                  + "2026-11-05,expense,Food,Bus snack,3.00\n"},
        "runs": [["4", "abc", "0", "99", "1", "maybe", "y", "7"]],
        "typed": "abc, 0, 99, then 1, maybe, y",
        "summary": "Bad IDs and 'maybe' rejected; item 1 deleted after 'y'",
        "expect": [("Please enter a whole number ID.", 1),
                   ("ID must be between 1 and 3.", 2),
                   ("Invalid choice. Please enter one of: y, n, yes, no", 1),
                   ("Deleted.", 1)],
    },
    {
        "name": "Near-limit warning (85% of budget)",
        "files": {"budgets.csv": BUDGET_HEADER + "Food,100.00\n",
                  "transactions.csv": TX_HEADER + "2026-11-04,expense,Food,Groceries,50.00\n"},
        "runs": [["2", "35", "1", "Snacks", "2026-11-05", "7"]],
        "typed": "Food budget $100, $50 spent, add $35",
        "summary": "Warning that 85% of the Food budget is used",
        "expect": [("! Careful: you have used 85% of your Food budget for 2026-11.", 1),
                   ("OVER BUDGET", 0)],
    },
    {
        "name": "Over-budget warning",
        "files": {"budgets.csv": BUDGET_HEADER + "Food,100.00\n",
                  "transactions.csv": TX_HEADER + "2026-11-04,expense,Food,Groceries,85.00\n"},
        "runs": [["2", "30", "1", "Snacks", "2026-11-05", "7"]],
        "typed": "Food budget $100, $85 spent, add $30",
        "summary": "Warning that Food is $15.00 over budget",
        "expect": [("!! OVER BUDGET: Food is $15.00 over its $100.00 limit for 2026-11.", 1)],
    },
    {
        "name": "Decimal rounding (0.10 + 0.20 vs 0.30 budget)",
        "files": {"budgets.csv": BUDGET_HEADER + "Food,0.30\n"},
        "runs": [["2", "0.10", "1", "Gum", "2026-11-01", "2", "0.20", "1", "Mint", "2026-11-02", "7"]],
        "typed": "0.10 then 0.20 with a 0.30 budget",
        "summary": "Exactly at the limit: 100% used, NOT 'over budget'",
        "expect": [("! Careful: you have used 100% of your Food budget for 2026-11.", 1),
                   ("OVER BUDGET", 0)],
    },
    {
        "name": "Data saved between runs (and comma in text)",
        "files": {},
        "runs": [["2", "4.50", "6", "Pens, pencils", "2026-11-02", "7"],   # run 1
                 ["3", "", "7"]],                                          # run 2 (restart)
        "typed": "Add 'Pens, pencils', exit, restart, view",
        "summary": "After restarting, the saved expense is loaded and shown",
        "expect": [("Loaded 0 transaction(s) and 0 budget(s).", 1),
                   ("Loaded 1 transaction(s) and 0 budget(s).", 1),
                   ("Pens, pencils", 3)],
    },
    {
        "name": "Summary: invalid month, then month with no data",
        "files": {"budgets.csv": BUDGET_HEADER + "Food,150.00\nTransport,200.00\n",
                  "transactions.csv": TX_HEADER
                  + "2026-11-01,income,Income,Allowance,500.00\n"
                  + "2026-11-03,expense,Food,Groceries,60.00\n"
                  + "2026-11-04,expense,Transport,Bus pass,45.00\n"
                  + "2026-11-06,expense,Food,Lunch and snacks,75.00\n"},
        "runs": [["6", "2026-13", "2025-01", "6", "2026-11", "7"]],
        "typed": "2026-13, 2025-01, then 2026-11",
        "summary": "Bad month rejected; empty month reported; Nov totals correct",
        "expect": [("Invalid month. Use the format YYYY-MM", 1),
                   ("No transactions found for 2025-01.", 1),
                   ("Income:   $500.00", 1), ("Expenses: $180.00", 1),
                   ("Balance:  $320.00", 1), ("Near limit", 1)],
    },
    {
        "name": "Corrupted CSV rows",
        "files": {"transactions.csv": TX_HEADER
                  + "2026-11-01,income,Income,Allowance,200.00\n"
                  + "not-a-date,expense,Food,Bad date,5\n"
                  + "2026-11-02,expense,Food,Bad amount,abc\n"
                  + "2026-11-03,gift,Food,Bad type,5\n"
                  + "2026-11-04,expense,Food,Negative,-5\n"
                  + "2026-11-05,expense,Gym,Bad category,5\n"},
        "runs": [["3", "", "7"]],
        "typed": "(file with 5 bad rows)",
        "summary": "Bad rows skipped and backed up; good row still loads",
        "expect": [("Note: skipped 5 unreadable row(s) in transactions.csv.", 1),
                   ("A backup of the original was saved as transactions.csv.bak.", 1),
                   ("Loaded 1 transaction(s) and 0 budget(s).", 1),
                   ("Traceback", 0)],
        "backup_expected": True,
    },
    {
        "name": "Input closed (Ctrl+D) does not crash",
        "files": {},
        "runs": [["3"]],     # inputs run out -> EOFError inside the program
        "typed": "(end of input)",
        "summary": "Program exits cleanly with no traceback",
        "expect": [("Goodbye! Your data has been saved.", 1), ("Traceback", 0)],
    },
]


# ----------------------------------------------------------------------
# Test machinery
# ----------------------------------------------------------------------
def run_program_once(inputs):
    """Run project.main() with scripted inputs; return everything it printed."""
    queue = iter(inputs)

    def fake_input(prompt=""):
        try:
            value = next(queue)
        except StopIteration:
            raise EOFError              # same thing that happens at end of input
        print(f"{prompt}{value}")       # echo like a terminal would
        return value

    real_input = builtins.input
    builtins.input = fake_input
    buffer = io.StringIO()
    try:
        with contextlib.redirect_stdout(buffer):
            project.main()
    finally:
        builtins.input = real_input
    return buffer.getvalue()


def run_test(test):
    """Run one test in a temporary folder. Returns (passed, raw_output, problems)."""
    with tempfile.TemporaryDirectory() as folder:
        folder = Path(folder)
        for name, content in test["files"].items():
            (folder / name).write_text(content, encoding="utf-8")

        # Point the program at the temporary files instead of the real ones.
        project.TRANSACTION_FILE = folder / "transactions.csv"
        project.BUDGET_FILE = folder / "budgets.csv"

        output = ""
        for number, inputs in enumerate(test["runs"], start=1):
            if len(test["runs"]) > 1:
                output += f"[program run {number}]\n"
            output += run_program_once(inputs)

        problems = []
        for text, count in test["expect"]:
            found = output.count(text)
            if found != count:
                problems.append(f"expected {count} x '{text}' but found {found}")
        if test.get("backup_expected") and not (folder / "transactions.csv.bak").exists():
            problems.append("backup file transactions.csv.bak was not created")
    return not problems, output, problems


def run_from_other_folder_test():
    """Run project.py from a different working folder; data must still be found."""
    with tempfile.TemporaryDirectory() as root:
        app, elsewhere = Path(root) / "app", Path(root) / "elsewhere"
        app.mkdir()
        elsewhere.mkdir()
        (app / "project.py").write_text((HERE / "project.py").read_text(encoding="utf-8"),
                                        encoding="utf-8")
        (app / "transactions.csv").write_text(
            TX_HEADER + "2026-11-03,expense,Food,Lunch,8.00\n", encoding="utf-8")

        result = subprocess.run([sys.executable, str(app / "project.py")],
                                input="3\n\n7\n", capture_output=True, text=True,
                                cwd=elsewhere, timeout=30)
        output = result.stdout
        problems = []
        if "Loaded 1 transaction(s) and 0 budget(s)." not in output:
            problems.append("saved data was not found next to project.py")
        if any(elsewhere.iterdir()):
            problems.append("files were created in the launch folder")
        if result.returncode != 0 or "Traceback" in result.stderr:
            problems.append("program crashed")
    return not problems, output, problems


def clean(output):
    """Remove menu / category noise lines for the readable transcript."""
    return "\n".join(line for line in output.splitlines() if not NOISE.match(line))


def main():
    write_log = "--log" in sys.argv
    results = []                       # (name, typed, summary, passed)
    log = ["# Testing Log (output of run_tests.py)\n",
           "Each block is the real program output for the inputs shown. "
           "Typed input appears after each prompt. Menu text and the category "
           "list are hidden to keep the log short.\n",
           f"Python {sys.version.split()[0]}; \"today\" in this run was {TODAY}.\n"]

    cases = [(t["name"], t["typed"], t["summary"], lambda t=t: run_test(t)) for t in TESTS]
    cases.append(("Run from a different folder", "python <path>/project.py (cwd elsewhere)",
                  "Saved data found next to project.py; nothing written elsewhere",
                  run_from_other_folder_test))

    for number, (name, typed, summary, runner) in enumerate(cases, start=1):
        passed, output, problems = runner()
        results.append((number, name, typed, summary, passed))
        block = [f"\n## T{number} - {name}\n", f"Input: `{typed}`\n",
                 "```", clean(output), "```", "",
                 f"Result: **{'PASS' if passed else 'FAIL'}**"]
        block += [f"- PROBLEM: {p}" for p in problems]
        log += block
        print("\n".join(block))

    print("\n" + "=" * 60)
    print(f"{'#':<4}{'Test':<52}Result")
    for number, name, _typed, _summary, passed in results:
        print(f"{number:<4}{name:<52}{'Pass' if passed else 'FAIL'}")
    total_pass = sum(1 for r in results if r[4])
    print(f"\n{total_pass} of {len(results)} tests passed.")

    if write_log:
        (HERE / "TESTING_LOG.md").write_text("\n".join(log) + "\n", encoding="utf-8")
        print("Wrote TESTING_LOG.md")
    return 0 if total_pass == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
