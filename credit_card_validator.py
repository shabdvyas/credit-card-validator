"""Credit Card Validator — validate card numbers with the Luhn algorithm.

Detects the card brand (Visa, Mastercard, American Express, Discover)
and checks the number with the Luhn checksum. No network access, no
real card data is stored or sent anywhere.
"""

import re
import sys


def clean(number: str) -> str:
    """Remove spaces and dashes from a card number."""
    return re.sub(r"[\s-]", "", number)


def luhn_check(number: str) -> bool:
    """Return True if the number passes the Luhn checksum."""
    digits = [int(d) for d in number]
    total = 0
    for i, d in enumerate(reversed(digits)):
        if i % 2 == 1:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def detect_brand(number: str) -> str:
    """Detect the card brand from its prefix and length."""
    if re.match(r"^4\d{12}(\d{3})?(\d{3})?$", number):
        return "Visa"
    if re.match(r"^(5[1-5]\d{14}|2[2-7]\d{14})$", number):
        return "Mastercard"
    if re.match(r"^3[47]\d{13}$", number):
        return "American Express"
    if re.match(r"^6(?:011|5\d{2})\d{12}$", number):
        return "Discover"
    return "Unknown"


def validate(number: str) -> dict:
    """Validate a card number and return a result dictionary."""
    raw = number.strip()
    digits = clean(raw)
    if not digits:
        return {"valid": False, "reason": "Empty input."}
    if not digits.isdigit():
        return {"valid": False, "reason": "Card number must contain digits only."}
    if not 13 <= len(digits) <= 19:
        return {"valid": False, "reason": f"Length {len(digits)} is invalid (expected 13-19 digits)."}
    brand = detect_brand(digits)
    if not luhn_check(digits):
        return {"valid": False, "brand": brand, "reason": "Failed the Luhn checksum."}
    return {"valid": True, "brand": brand, "reason": "Valid card number."}


def main() -> None:
    numbers = sys.argv[1:]
    if not numbers:
        print("Credit Card Validator")
        print("Enter a card number (or 'q' to quit). Test number: 4111 1111 1111 1111")
        while True:
            try:
                entry = input("Card number: ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
            if entry.lower() in ("q", "quit", "exit"):
                break
            numbers.append(entry)
            break
    for number in numbers:
        result = validate(number)
        status = "VALID" if result["valid"] else "INVALID"
        brand = result.get("brand", "Unknown")
        print(f"{number} -> {status} | Brand: {brand} | {result['reason']}")


if __name__ == "__main__":
    main()
