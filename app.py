# Password Generator

import random
import string

# Ask the user for the desired password length
length = int(input("Enter the desired password length: "))

# Create a string containing letters, digits, and special characters
characters = string.ascii_letters + string.digits + string.punctuation

# Generate a random password
password = ""
for i in range(length):
    password += random.choice(characters)

# Display the generated password
print("\nGenerated Password:")
print(password)
