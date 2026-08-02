"""
password strength checker
DecodeLabs Cyber Security Internship — Project 1 (Defensive Logic Track)
...
"""

from getpass import getpass
MIN_LENGTH = 8
STRONG_LENGTH = 12
COMMON_PASSWORDS = {
    "password", "password1", "123456", "12345678", "123456789",
    "qwerty", "abc123", "letmein", "admin", "welcome",
    "iloveyou", "monkey", "football", "111111", "000000",
}
SYMBOLS = set("!@#$%^&*()-_=+[]{};:'\",.<>/?\\|`~")

def analyze_password(password: str) -> dict:
    length = len(password)

    checks = {
        "min_length": length >= MIN_LENGTH,
        "strong_length": length >= STRONG_LENGTH,
        "has_upper": any(char.isupper() for char in password),
        "has_lower": any(char.islower() for char in password),
        "has_digit": any(char.isdigit() for char in password),
        "has_symbol": any(char in SYMBOLS for char in password),
        "is_common": password.lower() in COMMON_PASSWORDS,
    }

    variety_score = sum([
        checks["has_upper"],
        checks["has_lower"],
        checks["has_digit"],
        checks["has_symbol"],
    ])
    checks["length"] = length
    checks["variety_score"] = variety_score
    return checks

def classify_strength(checks: dict) -> str:
    if not checks["min_length"] or checks["is_common"]:
        return "WEAK"

    if checks["strong_length"] and checks["variety_score"] == 4:
        return "STRONG"

    if checks["min_length"] and checks["variety_score"] >= 3:
        return "MEDIUM"

    return "WEAK"

def build_feedback(checks: dict, strength: str) -> list:
    feedback = []

    if checks["is_common"]:
        feedback.append("This password appears on a common/leaked password list — pick a different one.")
    if not checks["min_length"]:
        feedback.append(f"Too short — use at least {MIN_LENGTH} characters (aim for {STRONG_LENGTH}+).")
    if not checks["has_upper"]:
        feedback.append("Add at least one uppercase letter (A–Z).")
    if not checks["has_lower"]:
        feedback.append("Add at least one lowercase letter (a–z).")
    if not checks["has_digit"]:
        feedback.append("Add at least one digit (0–9).")
    if not checks["has_symbol"]:
        feedback.append("Add at least one symbol (e.g. ! @ # $ % ^ & *).")
    if strength == "STRONG" and not feedback:
        feedback.append("Excellent — meets length and character variety requirements.")

    return feedback

def check_password(password: str) -> dict:
    checks = analyze_password(password)
    strength = classify_strength(checks)
    feedback = build_feedback(checks, strength)
    return {"strength": strength, "checks": checks, "feedback": feedback}

def print_report(password: str) -> None:
    result = check_password(password)
    checks = result["checks"]

    print("\n" + "=" * 40)
    print(f"  STRENGTH: {result['strength']}")
    print("=" * 40)
    print(f"  Length:            {checks['length']} chars")
    print(f"  Uppercase letter:  {'✔' if checks['has_upper'] else '✘'}")
    print(f"  Lowercase letter:  {'✔' if checks['has_lower'] else '✘'}")
    print(f"  Digit:             {'✔' if checks['has_digit'] else '✘'}")
    print(f"  Symbol:            {'✔' if checks['has_symbol'] else '✘'}")
    print(f"  On common list:    {'⚠ yes' if checks['is_common'] else 'no'}")
    print("-" * 40)
    for line in result["feedback"]:
        print(f"  • {line}")
    print("=" * 40 + "\n")

def main():
    print("DecodeLabs — Password Strength Checker")
    print("Type 'quit' to exit.\n")

    while True:
        try:
            pwd = getpass("Enter a password to check (hidden input): ")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if pwd.lower() == "quit":
            print("Goodbye.")
            break
        if not pwd:
            print("Please enter a password (or 'quit').")
            continue

        print_report(pwd)


if __name__ == "__main__":
    main()