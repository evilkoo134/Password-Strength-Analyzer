import string

def password_strength(password):
    score = 0

    upper_case = sum(char.isupper() for char in password)
    lower_case = sum(char.islower() for char in password)
    digit = sum(char.isdigit() for char in password)
    special_char = sum(char in string.punctuation for char in password)

    character_checks = [upper_case >=2,
                        lower_case >=2,
                        digit >=2,
                        special_char >=2]

    score += sum(character_checks)

    if len(password) >= 12:
        score += 2
    if len(password) >= 16:
        score += 2
    if len(password) >= 20:
        score += 2

    if score <= 2:
        return "Weak password."
    elif score <= 5:
        return "Okay password."
    elif score <= 7:
        return "Good password."
    else:
        return "Strong password."

def password_check(password):
    if len(password) < 8:
        return "Password must be at least 8 characters long."
    if not any(char.isupper() for char in password):
        return "Password must contain at least one uppercase letter."
    if not any(char.islower() for char in password):
        return "Password must contain at least one lowercase letter."
    if not any(char.isdigit() for char in password):
        return "Password must contain at least one number."
    if not any(char in string.punctuation for char in password):
        return "Password must contain at least one special character."
    
    return password_strength(password)
import string
