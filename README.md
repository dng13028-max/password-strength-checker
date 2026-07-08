# Password Strength & Breach Checker

A command-line tool written in Python that evaluates password strength and checks whether a password has appeared in known data breaches, using the [Have I Been Pwned](https://haveibeenpwned.com/API/v3#PwnedPasswords) API.

## Features

- Checks a password against 5 common strength criteria: length, uppercase letters, lowercase letters, numbers, and special characters
- Gives an overall score (out of 5) and a rating: Weak, Medium, or Strong
- Provides specific suggestions for improving a weak password
- Checks the password against real-world breach data without ever sending the actual password over the internet
- Color-codes the rating in the terminal (red for Weak, yellow for Medium, green for Strong)

## How the breach check works (k-anonymity)

Sending a plaintext password to a third-party API would be a security risk in itself. To avoid this, the tool:

1. Hashes the password locally using SHA-1
2. Sends only the **first 5 characters** of the hash to the Have I Been Pwned API
3. Receives back a list of all breached password hashes that share that same 5-character prefix (usually several hundred)
4. Compares the rest of the hash locally to check for a match

This means the full password, and even its full hash, never leave your computer. This technique is called **k-anonymity**.

## Requirements

- Python 3.x
- An internet connection (for the breach-check step)

Install dependencies with:
```
pip install -r requirements.txt
```

## Usage

```
python checker.py
```

You'll be prompted to enter a password, and the tool will print:
- The password's SHA-1 hash
- Whether it appears in known breaches (and how many times)
- A breakdown of which strength criteria it meets
- An overall score and rating
- Suggestions for improvement (if any)

## Example output

```
Enter a password to test: password123
SHA-1 hash: CBFDAC6008F9CAB4083784CBD1874F76618D2A97

WARNING: This password has been seen in 2266543 known data breaches!

Length is at least 8: True
Has an uppercase letter: False
Has a lowercase letter: True
Has a number: True
Has a special character: False

Score: 3 out of 5
Rating: Medium

Suggestions to improve your password:
- Add an uppercase letter
- Add a special character (like ! or @ or #)
```

## Disclaimer

This tool is for educational purposes. Passwords entered are hashed locally before any data is sent externally, but you should still avoid testing real, currently-in-use passwords.
