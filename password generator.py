import random
import string
letters = string.ascii_letters      # a-z A-Z
digits = string.digits              # 0-9
symbols = string.punctuation        # !@#$%^&*

all_chars = letters + digits + symbols
length = int(input("Enter password length: "))
password = ""

for i in range(length):
    password += random.choice(all_chars)
print("Generated Password:", password)