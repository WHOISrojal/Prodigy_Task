import re

# Small sample list (you can expand this or load from a file)
COMMON_PASSWORDS = {
    "password", "123456", "123456789", "qwerty", "abc123",
    "letmein", "admin", "welcome", "iloveyou", "monkey"
}

SPECIAL_CHARS = r"""!@#$%^&*()_+-=[]{}|;:'",.<>/?`~\\"""

def assess_password(password: str) -> dict:
    score = 0
    feedback = []

    # --- Length scoring ---
    length = len(password)
    if length < 8:
        feedback.append("Too short: use at least 12 characters (minimum 8).")
    elif 8 <= length < 12:
        score += 1
        feedback.append("Okay length, but 12+ characters is stronger.")
    elif 12 <= length < 16:
        score += 2
    else:
        score += 3

    # --- Character variety checks ---
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in SPECIAL_CHARS for c in password)

    if has_lower:
        score += 1
    else:
        feedback.append("Add lowercase letters (a-z).")

    if has_upper:
        score += 1
    else:
        feedback.append("Add uppercase letters (A-Z).")

    if has_digit:
        score += 1
    else:
        feedback.append("Add numbers (0-9).")

    if has_special:
        score += 1
    else:
        feedback.append("Add special characters (e.g., !@#$%).")

    # --- Common password check ---
    if password.lower() in COMMON_PASSWORDS:
        feedback.append("This password is very common and easy to guess.")
        score -= 3

    # --- Simple pattern checks (light penalties) ---
    if re.fullmatch(r"(.)\1{4,}", password):
        # e.g. "aaaaaa" or "111111"
        feedback.append("Avoid repeating the same character many times.")
        score -= 2

    if re.search(r"(0123|1234|2345|3456|4567|5678|6789|7890)", password):
        feedback.append("Avoid simple number sequences like 1234.")
        score -= 1

    if re.search(r"(abcd|bcde|cdef|defg|efgh|fghi|ghij)", password.lower()):
        feedback.append("Avoid simple letter sequences like abcd.")
        score -= 1

    # --- Clamp score into a reasonable range ---
    if score < 0:
        score = 0

    # --- Strength label ---
    if score <= 2:
        strength = "Very Weak"
    elif score <= 4:
        strength = "Weak"
    elif score <= 6:
        strength = "Moderate"
    elif score <= 8:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "password_length": length,
        "score": score,
        "strength": strength,
        "feedback": feedback if feedback else ["Good job — this password meets strong criteria."]
    }


def main():
    print("=== Password Strength Checker ===")
    pwd = input("Enter a password to test: ")

    result = assess_password(pwd)

    print("\n--- Results ---")
    print(f"Length: {result['password_length']}")
    print(f"Score: {result['score']}/10")
    print(f"Strength: {result['strength']}")
    print("\nFeedback:")
    for item in result["feedback"]:
        print(f"- {item}")


if __name__ == "__main__":
    main()
