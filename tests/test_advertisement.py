import allure
from methods.advertisement_methods import AdvertisementMethods
import pytest
from data import CATEGORIES, ADVERTISEMENT_ORIGINAL, ADVERTISEMENT_EDITED, ADVERTISEMENT_ID, Messages



@allure.title('Тестирование функциональности объявления')
class TestAdvertisement:

    @allure.title('Успешное создание объявления в любой категории')
    @pytest.mark.parametrize('advertisement_category', CATEGORIES)
    def test_create_advertisement_in_any_category_success(self, advertisement_category, auth_user):
        advertisement = AdvertisementMethods()
        auth_token = auth_user
        advertisement_data = ADVERTISEMENT_ORIGINAL
        advertisement_data['category'] = advertisement_category
        response = advertisement.create_advertisement(auth_token, advertisement_data)

        assert response.status_code == 201


    @allure.title('Успешное редактирование любого поля объявления владельцем объявления')
    def test_change_advertisement_success(self, auth_user):
        advertisement = AdvertisementMethods()
        auth_token = auth_user
        advertisement_data = ADVERTISEMENT_ORIGINAL
        response = advertisement.create_advertisement(auth_token, advertisement_data)
        advertisement_id = response.json()["id"]
        edited_response = advertisement.edit_advertisement(auth_token, advertisement_id, ADVERTISEMENT_EDITED)

        assert edited_response.status_code == 200


    @allure.title('Редактирование объявления, созданного не тем пользователем, под токеном которого производится редактирование')
    def test_change_advertisement_with_other_user_token_failure(self, auth_user):
        advertisement = AdvertisementMethods()
        auth_token = auth_user
        advertisement_id = ADVERTISEMENT_ID
        edited_response = advertisement.edit_advertisement(auth_token, advertisement_id, ADVERTISEMENT_EDITED)

        assert edited_response.status_code == 401 and edited_response.json()["message"] == Messages.EDIT_ADV_FAILURE



    @allure.title('Успешное удаление объявления')
    def test_delete_advertisement_success(self, auth_user):
        advertisement = AdvertisementMethods()
        auth_token = auth_user
        advertisement_data = ADVERTISEMENT_ORIGINAL
        response = advertisement.create_advertisement(auth_token, advertisement_data)
        advertisement_id = response.json()["id"]
        delete_response = advertisement.delete_advertisement(auth_token, advertisement_id)

        assert delete_response.status_code == 200 and delete_response.json()["message"] == Messages.REMOVE_ADV_SUCCESS