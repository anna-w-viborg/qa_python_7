import random
import string

class Generator:
    @staticmethod
    def login_generate(length):
        letters = string.ascii_lowercase
        random_login = ''.join(random.choice(letters) for i in range(length))
        return random_login

    @staticmethod
    def password_generate(length):
        letters = string.ascii_lowercase
        random_password = ''.join(random.choice(letters) for i in range(length))
        return random_password

    @staticmethod
    def name_generate(length):
        letters = string.ascii_lowercase
        random_name = ''.join(random.choice(letters) for i in range(length))
        return random_name

