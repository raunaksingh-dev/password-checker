def check_password(password):
    points = 0
    feedback = []

    if len(password)>=12:
        points+=1
    else:
        feedback.append("Length should be atleast 12 char")

    if any(c.isupper() for c in password):
        points += 1
    else:
        feedback.append("Add an uppercase letter")

    if any(c.islower() for c in password):
        points+=1
    else:
        feedback.append("Please add a lower case")
        
    if any(c.isdigit() for c in password):
        points+=1
    else:
        feedback.append("Please add atleast 1 digit")
        
    if any(not c.isalnum() for c in password):
        points+=1
    else:
        feedback.append("Please add a special char")

    return points, feedback


password = input("Enter password: ")
points, feedback = check_password(password)

if points<=2:
    print("weak")
elif points<=4:
    print("medium")
else:
    print("strong")

if len(feedback) != 0:
    print("suggestions: ") 
for suggest in feedback:
    print(suggest)