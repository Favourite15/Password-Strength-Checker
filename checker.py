import getpass

password = getpass.getpass("Enter your password here: ")

score = 0

if len(password) >= 8:
    score += 1

if any(char.isupper() for char in password):
    score += 1

if any(char.islower() for char in password):
    score += 1

if any(char.isdigit() for char in password):
    score += 1

if any(not char.isalnum() for char in password):
    score += 1

if score <= 2:
    print("Weak password")

elif score <= 4:
    print("Medium password")

else:
    print("Strong password!")
