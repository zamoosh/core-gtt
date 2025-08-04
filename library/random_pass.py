import string
import random


def generate_random_pass(length=6):
    characters = string.digits
    random_string = "".join(random.choice(characters) for _ in range(length))
    return random_string
