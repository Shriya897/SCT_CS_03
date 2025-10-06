import re

def assess_password_strength(password):
    score = 0
    criteria = {
        'length': len(password) >= 8,
        'uppercase': re.search(r'[A-Z]', password) is not None,
        'lowercase': re.search(r'[a-z]', password) is not None,
        'number': re.search(r'\d', password) is not None,
        'special': re.search(r'[^A-Za-z0-9]', password) is not None
    }
    score = sum(criteria.values())
    if score == 5:
        strength = "Strong"
    elif score >= 3:
        strength = "Medium"
    else:
        strength = "Weak"
    return strength, criteria

if __name__ == "__main__":
    pwd = input("Enter your password: ")
    strength, details = assess_password_strength(pwd)
    print(f"Password Strength: {strength}")
    print("Criteria met:")
    for k, v in details.items():
        print(f"  {k}: {'Yes' if v else 'No'}")