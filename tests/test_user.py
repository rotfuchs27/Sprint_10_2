import allure
from methods.user_methods import UserMethods
from helpers import DataGeneration
from data import Messages, EXISTING_USER


@allure.title('Тестирование функциональности пользователя')
class TestUser:

    @allure.title(
        'Успешная регистрация нового пользователя с уникальным email (генерировать новый email для каждого теста регистрации обязательно)')
    def test_signup_user_unique_email_success(self):
        user_methods = UserMethods()
        email = DataGeneration.generate_unique_email()
        password = DataGeneration.generate_random_string(12)

        response = user_methods.signup_user(email, password)

        assert response.status_code == 201

    @allure.title('Повторная регистрация пользователя (используется email который уже есть в БД)')
    def test_signup_user_already_used_email_failure(self):
        user_methods = UserMethods()
        email = EXISTING_USER['email']
        password = EXISTING_USER['password']

        response = user_methods.signup_user(email, password)

        assert response.status_code == 400 and response.json()['message'] == Messages.ALREADY_USED_EMAIL


    @allure.title('Успешная авторизация ранее зарегистрированного пользователя')
    def test_signin_registered_user_success(self):
        user_methods = UserMethods()
        email = EXISTING_USER['email']
        password = EXISTING_USER['password']

        response = user_methods.signin_user(email, password)

        assert response.status_code == 201