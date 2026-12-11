import hashlib 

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
common = load_common_passwords()
password = input("Enter password: ")
if password in common:
    print("weak")
    print("This is one of the 10,000 most common passwords. Choose something else.")
else:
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
