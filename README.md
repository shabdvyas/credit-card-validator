# Credit Card Validator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

Validate credit card numbers with the Luhn algorithm and detect the card brand (Visa, Mastercard, Amex, Discover).

## Features

- Validates card numbers with the Luhn checksum algorithm
- Detects the card brand: Visa, Mastercard, American Express, Discover
- Accepts numbers with spaces or dashes
- Clear VALID / INVALID result with a reason for every input

## How to Run

```bash
python3 credit_card_validator.py
```

Or pass a value directly as an argument, for example:

```bash
python3 credit_card_validator.py 4111111111111111
```

No extra packages are needed — Python's standard library only.

## Example Output

```
$ python3 credit_card_validator.py 4111111111111111
4111111111111111 -> VALID | Brand: Visa | Valid card number.

$ python3 credit_card_validator.py 4111111111111112
4111111111111112 -> INVALID | Brand: Visa | Failed the Luhn checksum.
```

## Author

**Shabd Vyas** — Junior AI Engineer

- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
