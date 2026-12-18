import hashlib 
import requests
from getpass import getpass


def check_password(password):
    points = 0
    feedback = []

    if len(password) >= 12:
        points += 1
    else:
        feedback.append("Use at least 12 characters")

    if any(c.isupper() for c in password):
        points += 1
    else:
        feedback.append("Add an uppercase letter")

    if any(c.islower() for c in password):
        points += 1
    else:
        feedback.append("Add a lowercase letter")

    if any(c.isdigit() for c in password):
        points += 1
    else:
        feedback.append("Add a number")

    if any(not c.isalnum() for c in password):
        points += 1
    else:
        feedback.append("Add a special character")

    return points, feedback


def load_common_passwords():
    password_set = set()
    with open("10k-most-common.txt") as f:
        for passw in f:
            clean = passw.strip()
            password_set.add(clean)

    return password_set


def sha1_hash(password):
    hashed = hashlib.sha1(password.encode()).hexdigest()
    return hashed.upper()


def check_breach(password):
    h = sha1_hash(password)
    prefix = h[:5]
    suffix = h[5:]

    url = "https://api.pwnedpasswords.com/range/" + prefix
    response = requests.get(url)

    for line in response.text.splitlines():
        line_suffix, count = line.split(":")
        if line_suffix == suffix:
            return int(count)
    return 0          

  
common = load_common_passwords()
password = getpass("Enter password: ")

breach_count = check_breach(password)

if password in common:
    print("weak")
    print("This is one of the 10,000 most common passwords. Choose something else.")
        
elif breach_count > 0:
    print("weak")
    print(f"This password has appeared in {breach_count:,} data breaches. Choose something else.")
else:
    print("No breaches found.")
    points, feedback = check_password(password)
      
    if points <= 2:
        print("weak")
    elif points <= 4:
        print("medium")
    else:
        print("strong")

    if len(feedback) != 0:
        print("suggestions: ")
        for suggest in feedback:
            print(suggest)