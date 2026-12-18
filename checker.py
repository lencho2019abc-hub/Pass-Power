"""Password Strength Checker - a simple command-line tool.

Rates a password from 0 to 5 and gives tips to improve it.
The password is read with hidden input and is never stored or sent anywhere.
"""

import getpass
import re

COMMON_PASSWORDS = {
    "password", "123456", "12345678", "123456789", "qwerty",
    "admin", "letmein", "welcome", "iloveyou", "abc123", "111111",
}

LABELS = ["Very weak", "Weak", "Weak", "Medium", "Strong", "Very strong"]


def check_password(pw: str) -> tuple[int, list[str]]:
    """Return (score from 0 to 5, list of improvement tips)."""
    score = 0
    tips = []

    if len(pw) >= 12:
        score += 2
    elif len(pw) >= 8:
        score += 1
        tips.append("Use 12 or more characters for a stronger password.")
    else:
        tips.append("Use at least 8 characters (12+ is better).")

    if re.search(r"[a-z]", pw) and re.search(r"[A-Z]", pw):
        score += 1
    else:
        tips.append("Mix uppercase and lowercase letters.")

    if re.search(r"\d", pw):
        score += 1
    else:
        tips.append("Add at least one number.")

    if re.search(r"[^\w\s]", pw):
        score += 1
    else:
        tips.append("Add a special character (e.g. !@#$).")

    if pw.lower() in COMMON_PASSWORDS:
        score = 0
        tips.append("This is a very common password. Avoid it.")

    return score, tips


def label(score: int) -> str:
    """Convert a numeric score into a readable label."""
    return LABELS[max(0, min(score, 5))]


def main() -> None:
    pw = getpass.getpass("Enter a password to test: ")
    score, tips = check_password(pw)
    print(f"\nStrength: {label(score)} ({score}/5)")
    for tip in tips:
        print(f"- {tip}")


if __name__ == "__main__":
    main()
