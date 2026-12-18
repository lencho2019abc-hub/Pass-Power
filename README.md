# Password Strength Checker

A simple command-line tool written in Python that rates password strength and gives tips to improve it.

## Features
- Checks length, upper/lowercase letters, digits, and special characters
- Flags very common passwords
- Hidden input: the password is never displayed, stored, or sent anywhere
- Unit tests included

## Requirements
- Python 3.9 or newer (no external libraries needed)

## Usage
```bash
python checker.py
```

## Example
```
Enter a password to test:

Strength: Medium (3/5)
- Use 12 or more characters for a stronger password.
- Add a special character (e.g. !@#$).
```

## Run the tests
```bash
pip install pytest
pytest
```

## How scoring works
| Rule | Points |
|------|--------|
| 8+ characters | 1 |
| 12+ characters | 2 |
| Upper and lowercase letters | 1 |
| Contains a number | 1 |
| Contains a special character | 1 |

A password found in the common-passwords list always scores 0.

## Ideas for improvement
- Check against a larger breached-password list
- Add entropy estimation
- Build a simple web or GUI version

## Author
Lencho Bayisa Mekonin, Computer Engineering student, University of Dubai
[LinkedIn](https://linkedin.com/in/lenchobayisa) | [GitHub](https://github.com/Lencho-codes)

## License
MIT, see the [LICENSE](LICENSE) file.
