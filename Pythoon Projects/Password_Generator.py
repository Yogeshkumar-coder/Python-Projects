import random
import string

# User input
length = int(input("Enter password length (minimum 4): "))

if length < 4:
    print("Password length must be at least 4.")
else:
    # Ensure at least one character from each category
    password = [
        random.choice(string.ascii_uppercase),
        random.choice(string.ascii_lowercase),
        random.choice(string.digits),
        random.choice(string.punctuation)
    ]

    # Remaining characters
    all_characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    for i in range(length - 4):
        password.append(random.choice(all_characters))

    # Shuffle the password
    random.shuffle(password)

    # Convert list to string
    final_password = "".join(password)

    print("Generated Password:", final_password)