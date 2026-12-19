# Name: Aastha Jha
# Roll No: Your Roll Number
# Unit: 1
# Question No: 1.2

paragraph = input("Enter a paragraph: ")
password = input("Enter your password: ")

# Word and sentence count
words = paragraph.split()
sentences = paragraph.count(".") + paragraph.count("!") + paragraph.count("?")

print("\n--- TEXT REPORT ---")
print("Total words:", len(words))
print("Total sentences:", sentences)
print("Uppercase letters:", sum(c.isupper() for c in paragraph))
print("Lowercase letters:", sum(c.islower() for c in paragraph))
print("Digits:", sum(c.isdigit() for c in paragraph))
print("Spaces:", paragraph.count(" "))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))

# Palindrome words
palindromes = [w for w in words if len(w) > 1 and w.lower().strip(".,!?") == w.lower().strip(".,!?")[::-1]]
print("Palindrome words:", palindromes)

# Reversed words
print("Reversed words:", [w[::-1] for w in words])

# Masked preview
print("Masked preview:", paragraph[:3] + "*" * max(0, len(paragraph) - 3))

# Password checking
score = 0

if len(password) >= 10:
    score += 1
if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1
if " " not in password:
    score += 1

print("\n--- PASSWORD REPORT ---")
print("Password strength:", score, "/ 5")