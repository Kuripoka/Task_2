import random
import string


def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string


def generate_email():
    username = generate_random_string(10)
    return f"{username}@example.com"

def generate_name():
    return generate_random_string(10)

def generate_password():
    return generate_random_string(10)

def generate_user_data():
    return {
        'email': generate_email(),
        'password': generate_password(),
        'name': generate_name()
    }