# Password Strength Checker

A Python command-line tool that rates a password, suggests how to improve it, and checks whether it has appeared in a known data breach, without sending the password anywhere.

## What it does

The checks run in this order:

1. **Common passwords:** compares the password with a list of 10,000 common passwords.
2. **Data breaches:** looks the password up in the Have I Been Pwned "Pwned Passwords" database.
3. **Strength score:** gives one point for each of these:
   - 12 or more characters
   - an uppercase letter
   - a lowercase letter
   - a number
   - a special character

| Score | Rating |
| --- | --- |
| 0–2 | Weak |
| 3–4 | Medium |
| 5 | Strong |

A password that is common or has been breached is always rated weak, whatever it would have scored.

## How to run it

You need Python 3 and an internet connection for the breach check.

```
git clone https://github.com/raunaksingh-dev/password-checker.git
cd password-checker
pip install -r requirements.txt
python pass_strength.py
```

## Example output

A common password:

```
weak
This is one of the 10,000 most common passwords. Choose something else.
```

A password that isn't in either list, but is short and has no special character:

```
No breaches found.
medium
suggestions: 
Use at least 12 characters
Add a special character
```

## How the breach check protects the password

The password never leaves your computer. The tool uses a method called **k-anonymity**:

1. It hashes the password with SHA-1 on your computer.
2. It sends only the first 5 of the hash's 40 characters to the API.
3. The API returns the rest of every breached hash that starts with those 5 characters.
4. The tool looks for a match on your computer.

Many different hashes share the same first 5 characters, so the API can't tell which password was checked.

SHA-1 is used here only because the API requires it. It is not a safe way to store passwords.

## What I learned

- Calling a REST API with `requests` and reading its response
- Hashing with `hashlib`
- Why a set is faster than a list for looking up one password among 10,000
- Keeping the scoring logic separate from input and output

## Limitations

- The score looks at length and character types only, so it can miss predictable patterns such as keyboard runs.
- A password that isn't found in a breach is not guaranteed to be safe.

## Credits

- Common password list: [SecLists](https://github.com/danielmiessler/SecLists)
- Breach data: [Have I Been Pwned](https://haveibeenpwned.com/Passwords)
