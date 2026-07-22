import random
import string

class DataGeneration:

    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    def generate_unique_email():
        random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=12))
        email = f"test_user_{random_str}@example.com"
        return email





