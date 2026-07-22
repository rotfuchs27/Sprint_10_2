from pathlib import Path

class Urls:
    BASE_URL = r'https://qa-desk.education-services.ru/api'
    SIGNUP = f'{BASE_URL}/signup'
    SIGNIN = f'{BASE_URL}/signin'
    ADD_ADV_URL = f'{BASE_URL}/create-listing'
    EDIT_ADV_URL = f'{BASE_URL}/update-offer'
    REMOVE_ADV_URL = f'{BASE_URL}/listings'

class Messages:
    ALREADY_USED_EMAIL = "Почта уже используется"
    EDIT_ADV_FAILURE = 'Оффер не найден или у вас нет прав на его редактирование'
    REMOVE_ADV_SUCCESS = 'Объявление удалено успешно'


EXISTING_USER = {
    "email": "existing_user@example.com",
    "password": "password"
}

CATEGORIES = ["Авто", "Книги", "Садоводство", "Хобби", "Технологии"]


ADVERTISEMENT_ORIGINAL = {
    'name': 'Книга по вязанию',
    'category': 'Книги',
    'condition': 'Б/У',
    'city': 'Санкт-Петербург',
    'description': 'Узоры для вязания',
    'price': '300',
    'images': ('images', open((Path(__file__).parent / "assets" / "book1.jpg").resolve(), 'rb'), 'image/jpg')
}

ADVERTISEMENT_EDITED = {
    'name': 'Вязание на спицах',
    'category': 'Хобби',
    'condition': 'Новый',
    'city': 'Екатеринбург',
    'description': 'Научись вязать зверушек',
    'price': '500',
    'images': ('images', open((Path(__file__).parent / "assets" / "book2.jpg").resolve(), 'rb'), 'image/jpg')
}

ADVERTISEMENT_ID = 0