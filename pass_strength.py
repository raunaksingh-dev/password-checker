def check_password(password):
    points=0
    if len(password) >= 12:
        points+=1
    for c in password:
        if c.isupper():
            points+=1
            break
    for k in password:
        if k.islower():
            points+=1
            break
    for i in password:
        if i.isdigit():
            points+=1
            break
    for l in password:
        if not l.isalnum():
            points +=1
            break
    return points
        
password = input("Enter password: ")
points=check_password(password)
if points<=2:
    print("weak")
elif points<=4:
    print("medium")
else:
    print("strong")
    
    
