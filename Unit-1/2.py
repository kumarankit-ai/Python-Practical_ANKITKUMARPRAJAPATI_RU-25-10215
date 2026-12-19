# Ankit Kumar Prajapati
# ERP - RU-25-10215

import re

text = input("Enter a paragraph: ")

words = text.split()

print("\n--- Text Analysis ---")
print("Total Characters:", len(text))
print("Total Words:", len(words))
print("Total Sentences:", len(re.findall(r'[.!?]+', text)))

print("\nReversed Words:")
print(" ".join(words[::-1]))

print("\nPalindrome Words:")
for word in words:
    clean_word = re.sub(r'[^a-zA-Z]', '', word).lower()
    if len(clean_word) > 1 and clean_word == clean_word[::-1]:
        print(clean_word)

print("\n--- Sensitive Information Masking ---")

emails = re.findall(r'\b[\w.-]+@[\w.-]+\.\w+\b', text)
phones = re.findall(r'\b\d{10}\b', text)

masked_text = text

for email in emails:
    masked_text = masked_text.replace(email, "********")

for phone in phones:
    masked_text = masked_text.replace(phone, "XXXXXX" + phone[-4:])

print("Original Text:", text)
print("Masked Text:", masked_text)

print("\n--- Password Auditor ---")

password = input("Enter a password to check: ")

checks = {
    "Minimum 8 characters": len(password) >= 8,
    "Contains uppercase letter": bool(re.search(r'[A-Z]', password)),
    "Contains lowercase letter": bool(re.search(r'[a-z]', password)),
    "Contains digit": bool(re.search(r'\d', password)),
    "Contains special character": bool(re.search(r'[^A-Za-z0-9]', password))
}

for condition, result in checks.items():
    print(condition + ":", "Passed" if result else "Failed")

if all(checks.values()):
    print("Password Strength: Strong")
else:
    print("Password Strength: Weak")