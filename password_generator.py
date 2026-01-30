import random
import string


def generate_password(length=16):
    """Generate a random password with letters, digits, and special characters."""
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


if __name__ == "__main__":
    length = int(input("Enter password length (default 16): ") or 16)
    password = generate_password(length)
    print(f"Generated password: {password}")
