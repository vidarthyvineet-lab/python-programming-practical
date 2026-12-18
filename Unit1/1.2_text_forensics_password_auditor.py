# Name: VINEET VIDYARTHI
# ERP / Roll Number: 11679
# Section: 3A
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question Number: 1.2

import re
import string


def mask_email(text):
    """Mask the middle of email usernames while preserving the domain."""
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    def replace(match):
        email = match.group(0)
        local, domain = email.split("@", 1)
        if len(local) <= 2:
            masked_local = local[0] + "*" * max(1, len(local) - 1)
        else:
            masked_local = local[:2] + "*" * (len(local) - 2)
        return masked_local + "@" + domain

    return re.sub(pattern, replace, text)


def mask_phone(text):
    """Mask phone-like digit sequences, leaving only the last four digits."""
    def replace(match):
        raw = match.group(0)
        digits = re.sub(r"\D", "", raw)
        if len(digits) < 10:
            return raw
        masked = "*" * (len(digits) - 4) + digits[-4:]
        return masked

    return re.sub(r"(?<!\d)(?:\+?\d[\d() .-]{8,}\d)(?!\d)", replace, text)


def analyze_paragraph(paragraph):
    words = re.findall(r"[A-Za-z0-9']+", paragraph)
    sentences = [part for part in re.split(r"[.!?]+", paragraph) if part.strip()]
    palindrome_words = [word for word in words if len(word) > 1 and word.lower() == word[::-1].lower()]
    reversed_words = [word[::-1] for word in words]

    breakdown = {
        "Uppercase letters": sum(char.isupper() for char in paragraph),
        "Lowercase letters": sum(char.islower() for char in paragraph),
        "Digits": sum(char.isdigit() for char in paragraph),
        "Special symbols": sum(not char.isalnum() and not char.isspace() for char in paragraph),
        "Spaces": sum(char.isspace() for char in paragraph),
    }

    return words, sentences, palindrome_words, reversed_words, breakdown


def audit_password(password):
    rules = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "Contains no spaces": not any(c.isspace() for c in password),
    }
    return rules, sum(rules.values())


def main():
    print("TEXT FORENSICS & PASSWORD POLICY AUDITOR")
    print("Press Enter to use the included sample paragraph/password.\n")
    paragraph = input("Enter a multi-word paragraph: ").strip()
    if not paragraph:
        paragraph = ("Madam, the radar detected 2 signals. Python makes text analysis useful! "
                     "Contact vineet@example.com or call 9876543210.")

    password = input("Enter a candidate password: ")
    if not password:
        password = "StrongPass1!"

    words, sentences, palindromes, reversed_words, breakdown = analyze_paragraph(paragraph)
    print("\n--- TEXT REPORT ---")
    print(f"Word count: {len(words)}")
    print(f"Sentence count: {len(sentences)}")
    for label, count in breakdown.items():
        print(f"{label}: {count}")
    print("Palindrome words:", ", ".join(palindromes) if palindromes else "None")
    print("Reversed words:", " ".join(reversed_words) if reversed_words else "None")

    masked_preview = mask_phone(mask_email(paragraph))
    print("Masked preview:", masked_preview)

    rules, score = audit_password(password)
    print("\n--- PASSWORD POLICY REPORT ---")
    for rule, passed in rules.items():
        print(f"{'[PASS]' if passed else '[FAIL]'} {rule}")
    print(f"Password strength: {score}/5")
    if score == 5:
        print("Assessment: Strong password")
    elif score >= 3:
        print("Assessment: Medium password")
    else:
        print("Assessment: Weak password")


if __name__ == "__main__":
    main()
