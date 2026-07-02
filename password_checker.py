import string

# create a function and the chceck the password length
def password_checker(password):
    if len(password) < 8:
        return 'WEAK (IMMEDIATE FAIL: EXPONENTIAL BRUTE FORCE RISK)'
# check if it contains upper letter or contain digit 
    has_upper = any(char.isupper() for char in password)
    has_digit = any(char.isdigit() for char in password)

# check if it contains any special symbols
    symbols = string.punctuation
    has_symbols = any(char in symbols for char in password)

# chcek if the conditions were met
    conditions_met = sum([has_upper, has_digit, has_symbols])
    if conditions_met == 3:
        return "STRONG (Excellent entropy and complexity)"
    elif conditions_met == 2:
        return "MEDIUM (Good, but consider adding more character variety)"
    else:
        return "WEAK (Lacks sufficient character variety)"


if __name__ == "__main__":
    print("=== DecodeLabs Password Strength Checker ===")
    user_password = input('\nInput password: ')
    result = password_checker(user_password)

    print("-" * 40)
    print(f"Result: {result}")
    print("-" * 40)
