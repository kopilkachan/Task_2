import allure
import requests
from data import URL

class UserApi:

    @staticmethod
    @allure.step('Создание пользователя')
    def create_user(payload):
        return requests.post(URL.BASE_URL + URL.CREATE_USER, json=payload)

    @staticmethod
    @allure.step('Удаление пользователя')
    def delete_user(token):
        return requests.delete(URL.BASE_URL + URL.DELETE_USER, headers={"Authorization": token})

    @staticmethod
    @allure.step('Логин пользователя')
    def login_user(payload):
        return requests.post(URL.BASE_URL + URL.LOGIN_USER, json=payload)

    @staticmethod
    @allure.step('Изменение данных пользователя')
    def edit_data_user(payload, auth=None):
        headers = {}
        if auth:
            headers["Authorization"] = auth
        return requests.patch(URL.BASE_URL + URL.EDIT_USER, headers=headers, json=payload)
    