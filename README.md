# Password Strength Checker

A Python CLI tool that analyzes a password and classifies it as **WEAK**, **MEDIUM**, or **STRONG** based on length and character variety, with actionable feedback on how to improve it.

Built as Project 1 of the DecodeLabs Cyber Security Internship (2026 batch) — the "Defensive Logic Track."

## Features

- Length-based validation (immediate fail under 8 characters)
- Character variety checks: uppercase, lowercase, digits, symbols
- Common/leaked password blocklist check
- Human-readable feedback explaining exactly what to fix
- Hidden password input (no plaintext echoed to the terminal)
- Full automated test suite (`unittest`)

## How it classifies

| Strength | Criteria |
|---|---|
| **WEAK** | Under 8 characters, OR appears on the common password list |
| **MEDIUM** | 8+ characters AND at least 3 of the 4 variety checks pass |
| **STRONG** | 12+ characters AND all 4 variety checks pass |

## Usage

```bash
python3 password_strength_checker.py
```

You'll be prompted to enter a password (input is hidden). Type `quit` to exit.

Example output:
```
========================================
  STRENGTH: MEDIUM
========================================
  Length:            14 chars
  Uppercase letter:  ✘
  Lowercase letter:  ✔
  Digit:             ✔
  Symbol:            ✔
  On common list:    no
----------------------------------------
  • Add at least one uppercase letter (A–Z).
========================================
```

## Running the tests

```bash
python3 -m unittest test_password_strength_checker.py -v
```

All 5 tests should pass, covering boundary cases: too-short, common-password, medium, strong, and long-but-low-variety passwords.

## Design notes

- Logic is split into separate, single-purpose functions (`analyze_password`, `classify_strength`, `build_feedback`) following an Input → Process → Output structure — each stage is independently testable.
- Uses Python's `any()` with generator expressions for short-circuit character checks instead of manual loops.
- Uses `getpass` instead of `input()` so passwords aren't echoed to the screen while typing.

## Author

Makuei Geu Makuei — Cybersecurity specialist, co-founder of [Hol Community Library and Digital Solutions](https://github.com/Makuei50), Kakuma Refugee Camp, Kenya.
