import requests
import allure
from data import Urls

class UserMethods:
    @allure.step('Создание нового пользователя')
    def signup_user(self, email, password):
        payload = {
            "email": email,
            "password": password,
            "submitPassword": password
        }
        response = requests.post(
            url=Urls.SIGNUP,
            data=payload
        )
        return response

    @allure.step('Авторизация пользователя')
    def signin_user(self, email, password):
        payload = {
            "email": email,
            "password": password
        }
        response = requests.post(
            url=Urls.SIGNIN,
            data=payload,
        )
        return response