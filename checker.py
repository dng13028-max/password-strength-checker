import hashlib
import urllib.request
import getpass
from colorama import init, Fore, Style

init(autoreset=True)

password = getpass.getpass("Enter a password to test: ")

sha1_hash = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
print("SHA-1 hash:", sha1_hash)

hash_prefix = sha1_hash[:5]
hash_suffix = sha1_hash[5:]

url = "https://api.pwnedpasswords.com/range/" + hash_prefix
response = urllib.request.urlopen(url)
response_text = response.read().decode("utf-8")

breach_count = 0
for line in response_text.splitlines():
    suffix, count = line.split(":")
    if suffix == hash_suffix:
        breach_count = int(count)

print("")
if breach_count > 0:
    print("WARNING: This password has been seen in", breach_count, "known data breaches!")
else:
    print("Good news: this password was not found in any known breaches.")

has_upper = False
has_lower = False
has_digit = False
has_special = False
special_characters = "!@#$%^&*()-_=+[]{};:,.<>?/"

for char in password:
    if char.isupper():
        has_upper = True
    if char.islower():
        has_lower = True
    if char.isdigit():
        has_digit = True
    if char in special_characters:
        has_special = True

print("")
print("Length is at least 8:", len(password) >= 8)
print("Has an uppercase letter:", has_upper)
print("Has a lowercase letter:", has_lower)
print("Has a number:", has_digit)
print("Has a special character:", has_special)

score = 0
if len(password) >= 8:
    score += 1
if has_upper:
    score += 1
if has_lower:
    score += 1
if has_digit:
    score += 1
if has_special:
    score += 1

print("")
print("Score:", score, "out of 5")

if score <= 2:
    rating = "Weak"
    color = Fore.RED
elif score <= 4:
    rating = "Medium"
    color = Fore.YELLOW
else:
    rating = "Strong"
    color = Fore.GREEN

print("Rating:", color + rating)

suggestions = []
if len(password) < 8:
    suggestions.append("Make it at least 8 characters long")
if not has_upper:
    suggestions.append("Add an uppercase letter")
if not has_lower:
    suggestions.append("Add a lowercase letter")
if not has_digit:
    suggestions.append("Add a number")
if not has_special:
    suggestions.append("Add a special character (like ! or @ or #)")

print("")
if suggestions:
    print("Suggestions to improve your password:")
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("Great job! Your password meets all the criteria.")
