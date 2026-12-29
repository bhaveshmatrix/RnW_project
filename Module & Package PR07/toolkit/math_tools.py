import math


def factorial(number):
    if number < 0:
        raise ValueError("Negative number not allowed")

    return math.factorial(number)


def compound_interest(principal, rate, time):
    if principal < 0 or rate < 0 or time < 0:
        raise ValueError("Values cannot be negative")

    amount = principal * (1 + rate / 100) ** time

    return round(amount, 2)


def trigonometry(angle):
    radians = math.radians(angle)

    return {
        "sin": round(math.sin(radians), 4),
        "cos": round(math.cos(radians), 4),
        "tan": round(math.tan(radians), 4)
        if not math.isclose(math.cos(radians), 0, abs_tol=1e-12)
        else "Undefined"
    }


def circle_area(radius):
    if radius < 0:
        raise ValueError("Radius cannot be negative")

    return round(math.pi * radius ** 2, 2)


def logarithm(number, base=10):
    if number <= 0 or base <= 0 or base == 1:
        raise ValueError("Invalid logarithm values")

    return math.log(number, base)
