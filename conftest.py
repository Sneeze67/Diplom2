import pytest
import string
import random
@pytest.fixture(scope='function')
def generate_random_user_string():
        letters = string.ascii_lowercase
        registers_data = {"email":''.join(random.choice(letters) for i in range(10)) + '@gmail.com',
                   "password": ''.join(random.choice(letters) for i in range(10)),
                   "name": ''.join(random.choice(letters) for i in range(10))}
        return registers_data
@pytest.fixture(scope='function')
def generate_random_string():
        letters = string.ascii_lowercase
        return ''.join(random.choice(letters) for i in range(8))
