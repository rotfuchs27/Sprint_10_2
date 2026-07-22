import requests
import allure
from data import Urls
from requests_toolbelt import MultipartEncoder

class AdvertisementMethods:

    @allure.step('Создание объявления')
    def create_advertisement(self, auth_token, advertisement_data):
        payload = MultipartEncoder(advertisement_data)
        response = requests.post(
            url=Urls.ADD_ADV_URL,
            data=payload,
            headers={'Authorization': auth_token, 'Content-Type': payload.content_type}
        )
        return response

    @allure.step('Редактирование объявления')
    def edit_advertisement(self, auth_token, advertisement_id, new_advertisement_data):
        payload = MultipartEncoder(new_advertisement_data)
        response = requests.patch(
            url=f'{Urls.EDIT_ADV_URL}/{advertisement_id}',
            data=payload,
            headers={'Authorization': auth_token, 'Content-Type': payload.content_type}
        )
        return response

    @allure.step('Удаление объявления')
    def delete_advertisement(self, auth_token, advertisement_id):
        response = requests.delete(
            url=f'{Urls.REMOVE_ADV_URL}/{advertisement_id}',
            headers={'Authorization': auth_token}
        )
        return response