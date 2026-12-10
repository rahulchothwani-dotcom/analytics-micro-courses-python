"""
Exercise 7: Password Checker
Checks whether a password is strong and reports which rules pass and fail.

Rules (from the exercise):
  1. At least 8 characters long
  2. Contains at least one uppercase letter
  3. Contains at least one lowercase letter
  4. Contains at least one number
Extension (beyond the brief): an optional special-character check, a strength
score, and a loop so the user can retry until the password is strong.
"""


def check_password(password):
    """Return a dictionary of rule description -> True/False."""
    return {
        "At least 8 characters long": len(password) >= 8,
        "Contains an uppercase letter": any(ch.isupper() for ch in password),
        "Contains a lowercase letter": any(ch.islower() for ch in password),
        "Contains a number": any(ch.isdigit() for ch in password),
        # Extra rule (not required, shown as a bonus)
        "Contains a special character (bonus)": any(not ch.isalnum() for ch in password),
    }


def strength_label(score, total):
    """Turn the number of rules passed into a word."""
    if score == total:
        return "Very strong"
    if score >= total - 1:
        return "Strong"
    if score >= 3:
        return "Medium"
    return "Weak"


def main():
    print("=== Password Strength Checker ===")
    while True:
        password = input("Enter a password: ")
        results = check_password(password)

        print("\nRule check:")
        for rule, passed in results.items():
            status = "PASS" if passed else "FAIL"
            print(f"  [{status}] {rule}")

        # The four required rules decide whether the password is accepted
        required = list(results.values())[:4]
        score = sum(results.values())
        print(f"\nScore: {score}/{len(results)} -> {strength_label(score, len(results))}")

        if all(required):
            print("Your password meets all the required rules. Well done!")
            break
        print("Your password is not strong enough. Please try again.\n")


if __name__ == "__main__":
    main()
