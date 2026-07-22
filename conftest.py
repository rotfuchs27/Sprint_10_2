import pytest
from data import EXISTING_USER
from methods.user_methods import UserMethods

@pytest.fixture
def auth_user():
    user_methods = UserMethods()
    signin_response = user_methods.signin_user(EXISTING_USER['email'], EXISTING_USER['password'])
    if signin_response.status_code == 201:
        yield f'Bearer {signin_response.json()['token']['access_token']}'