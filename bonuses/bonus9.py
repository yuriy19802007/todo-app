password = input("Enter your password: ")
result = {}

if len(password) >= 8:
    result['length'] = True
else:
    result['length'] = False

isDigit = False

for char in password:
    if char.isdigit():
        isDigit = True


result['isDigit'] = isDigit

isUpper = False

for char in password:
    if char.isupper():
        isUpper = True

result['isUpper'] = isUpper

if all(result.values()):
    print("The Strong password")
else:
    print("The Weak password!")
