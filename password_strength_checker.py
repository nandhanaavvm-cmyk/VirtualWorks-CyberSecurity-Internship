import re


def evaluate_password(password: str):
    score = 0
    feedback = []

    # 1. Check Length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        feedback.append("Increase password length to at least 12 characters for stronger security.")
    else:
        feedback.append("Password is too short. Use at least 8–12 characters.")

    # 2. Check Uppercase Letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A–Z).")

    # 3. Check Lowercase Letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a–z).")

    # 4. Check Numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Include at least one number (0–9).")

    # 5. Check Special Characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-\\/\[\];'`~+=]", password):
        score += 1
    else:
        feedback.append("Include at least one special character (e.g., @, #, $, %, !).")

    # 6. Check for Common Weak Patterns
    common_patterns = ["1234", "password", "qwerty", "admin", "letmein", "welcome", "1111"]
    if any(pattern in password.lower() for pattern in common_patterns):
        score = max(0, score - 2)
        feedback.append("Avoid common words or predictable sequences like '1234' or 'password'.")

    # Classify Strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    elif score == 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return strength, score, feedback


def main():
    print("=== Password Strength Checker ===")
    password = input("Enter a password to evaluate: ")

    if not password:
        print("Error: Password cannot be empty.")
        return

    strength, score, feedback = evaluate_password(password)

    print(f"\nPassword Strength : {strength} ({score}/6)")
    if feedback:
        print("Suggestions to improve:")
        for tip in feedback:
            print(f" - {tip}")
    else:
        print("Great job! Your password meets all security criteria.")


if __name__ == "__main__":
    main()
