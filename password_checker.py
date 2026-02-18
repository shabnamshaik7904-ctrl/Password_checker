password = input("Enter your password: ")

length = len(password)

has_upper = False
has_lower = False
has_digit = False
has_special = False

for char in password:
    if char.isupper():
        has_upper = True
    elif char.islower():
        has_lower = True
    elif char.isdigit():
        has_digit = True
    else:
        has_special = True

score = 0

if length >= 8:
    score += 1
if has_upper:
    score += 1
if has_lower:
    score += 1
if has_digit:
    score += 1
if has_special:
    score += 1

# Strength checking
if score <= 1:
    print("Password Strength: Very Weak")
elif score == 2:
    print("Password Strength: Weak")
elif score == 3:
    print("Password Strength: Medium")
elif score == 4:
    print("Password Strength: Strong")
else:
    print("Password Strength: Very Strong")

# Suggestions
print("\nSuggestions to improve:")

if length < 8:
    print("- Use at least 8 characters.")
if not has_upper:
    print("- Add uppercase letters.")
if not has_lower:
    print("- Add lowercase letters.")
if not has_digit:
    print("- Include numbers.")
if not has_special:
    print("- Add special characters like !, @, #, etc.")