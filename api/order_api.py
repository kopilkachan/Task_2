import allure
import requests
from data import URL

class OrderApi:

    @staticmethod
    @allure.step('Создание заказа')
    def create_order(payload=None, auth=None):
        headers = {}
        if auth:
            headers["Authorization"] = auth
        return requests.post(URL.BASE_URL + URL.CREATE_ORDER, headers=headers, json=payload)

    @staticmethod
    @allure.step('Получение заказов пользователя')
    def get_user_order(auth=None):
        headers = {}
        if auth:
            headers["Authorization"] = auth
        return requests.get(URL.BASE_URL + URL.CREATE_ORDER, headers=headers)