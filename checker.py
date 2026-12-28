"""Simple password strength checker (educational project)."""
import math
import string
from pathlib import Path
from getpass import getpass

COMMON = {"123456", "password", "123456789", "qwerty", "azerty",
          "12345678", "111111", "admin", "welcome", "iloveyou"}


LIST_FILE = Path(__file__).with_name("common.txt")
if LIST_FILE.exists():
    words = LIST_FILE.read_text(encoding="utf-8").splitlines()
    COMMON.update(w.strip().lower() for w in words if w.strip())


def check_password(password):
    """Return (strength, estimated_bits, tips)."""
    if password.lower() in COMMON:
        return "Very weak", 0, ["This is a very common password."]

    groups = [
        (string.ascii_lowercase, "Add lowercase letters."),
        (string.ascii_uppercase, "Add uppercase letters."),
        (string.digits, "Add digits."),
        (string.punctuation, "Add symbols."),
    ]
    pool, tips = 0, []
    for chars, tip in groups:
        if any(c in chars for c in password):
            pool += len(chars)
        else:
            tips.append(tip)
    if any(c not in string.ascii_letters + string.digits + string.punctuation
           for c in password):
        pool += 32

    # Upper bound: assumes characters are chosen at random
    bits = len(password) * math.log2(pool) if pool else 0
    if len(set(password)) <= len(password) // 2:
        bits /= 2
        tips.append("Avoid repeated characters.")
    if len(password) < 12:
        tips.append("Use at least 12 characters.")

    if bits < 40:
        strength = "Weak"
    elif bits < 70 or len(password) < 12:
        strength = "Medium"
    else:
        strength = "Strong"
    return strength, round(bits), tips


def main():
    password = getpass("Password (hidden): ")
    strength, bits, tips = check_password(password)
    print(f"Strength: {strength} (~{bits} bits)")
    for tip in tips:
        print(f"- {tip}")


if __name__ == "__main__":
    main()
