import random
import secrets
import string


def random_number(minimum, maximum):
    if minimum > maximum:
        raise ValueError("Invalid range")

    return random.randint(minimum, maximum)


def random_list(count, minimum, maximum):
    if count < 0 or minimum > maximum:
        raise ValueError("Invalid input")

    return [random.randint(minimum, maximum) for i in range(count)]


def generate_password(length):
    if length <= 0:
        raise ValueError("Invalid password length")

    characters = string.ascii_letters + string.digits + string.punctuation

    password = "".join(
        secrets.choice(characters) for i in range(length)
    )

    return password


def generate_otp(digits=6):
    if digits <= 0:
        raise ValueError("Invalid OTP length")

    return "".join(
        str(secrets.randbelow(10)) for i in range(digits)
    )
