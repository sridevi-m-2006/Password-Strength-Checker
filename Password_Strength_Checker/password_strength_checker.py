
import re

def check_password_strength(password):

    score = 0
    feedback = []

    # Check password length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12 or more is better).")

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # Check numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Include at least one number (0-9).")

    # Check special characters
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("Include a special character (!, @, #, etc.).")

    # Classify password strength
    if score >= 6:
        strength = "STRONG"
    elif score >= 4:
        strength = "MEDIUM"
    else:
        strength = "WEAK"

    return strength, feedback, score


# Main program
print("=" * 45)
print("       PASSWORD STRENGTH CHECKER")
print("=" * 45)

password = input("Enter your password: ")

strength, feedback, score = check_password_strength(password)

print("\n---------- PASSWORD ANALYSIS ----------")

print("Password Length:", len(password))
print("Security Score:", score, "/ 6")
print("Password Strength:", strength)

if strength == "STRONG":
    print("\nExcellent! Your password meets all checks.")
else:
    print("\nSuggestions to improve your password:")

    for suggestion in feedback:
        print("-", suggestion)

print("\n---------------------------------------")
print("Password strength checking completed!")
