# Password Strength Analyzer
# This program evaluates the strength of a user-provided password.

import string

def check_password_strength(password):
    score = 0

    # Check password length
    if len(password) >= 8:
        score += 1

    # Check for uppercase letters
    if any(char.isupper() for char in password):
        score += 1

    # Check for lowercase letters
    if any(char.islower() for char in password):
        score += 1

    # Check for digits
    if any(char.isdigit() for char in password):
        score += 1

    # Check for special characters
    if any(char in string.punctuation for char in password):
        score += 1

    return score


def main():
    print("Password Strength Analyzer")
    password = input("Welcome to Password Analyzer please Enter your password: ")

    score = check_password_strength(password)

    # Determine strength level
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    print("Password Strength:", strength)

    # Provide suggestions if not strong
    if strength != "Strong":
        print("Suggestions:")
        if len(password) < 8:
            print("- Use at least 8 characters.")
        if not any(char.isupper() for char in password):
            print("- Add uppercase letters.")
        if not any(char.islower() for char in password):
            print("- Add lowercase letters.")
        if not any(char.isdigit() for char in password):
            print("- Add numbers.")
        if not any(char in string.punctuation for char in password):
            print("- Add special characters.")

if __name__ == "__main__":
    main()
