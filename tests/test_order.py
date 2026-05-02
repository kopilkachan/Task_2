import pytest
import allure
from api.order_api import OrderApi
from data import Ingredients, OrderParamData, AnswerMessage


class TestCreateOrder:

    @allure.title('Создание заказа с авторизацией — ошибки')
    @pytest.mark.parametrize("payload, expected_status, expected_body", [
        (Ingredients.EMPTY, 400, AnswerMessage.NO_INGREDIENTS),
        (Ingredients.INVALID_HASH, 500, None)
    ])
    def test_create_order_errors_with_auth(self, create_user, payload, expected_status, expected_body):
        with allure.step('Отправка post запроса на создание заказа'):
            token = create_user["response"].json().get("accessToken")
            response = OrderApi.create_order(payload, auth=token)
        assert response.status_code == expected_status
        if expected_body is not None:
            assert response.json() == expected_body

    @allure.title('Создание заказа без авторизации — ошибки')
    @pytest.mark.parametrize("payload, expected_status, expected_body", [
        (Ingredients.EMPTY, 400, AnswerMessage.NO_INGREDIENTS),
        (Ingredients.INVALID_HASH, 500, None)
    ])
    def test_create_order_errors_no_auth(self, payload, expected_status, expected_body):
        with allure.step('Отправка post запроса на создание заказа'):
            response = OrderApi.create_order(payload)
        assert response.status_code == expected_status
        if expected_body is not None:
            assert response.json() == expected_body

    @allure.title('Создание заказа с авторизацией')
    def test_create_order_with_auth_200(self, create_user):
        with allure.step('Отправка post запроса на создание заказа с токеном'):
            token = create_user["response"].json().get("accessToken")
            response = OrderApi.create_order(Ingredients.VALID, auth=token)

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "ingredients" in body["order"]
        assert "owner" in body["order"]

    @allure.title('Создание заказа без авторизации')
    def test_create_order_without_auth_200(self):
        with allure.step('Отправка post запроса на создание заказа без токена'):
            response = OrderApi.create_order(Ingredients.VALID)

        assert response.status_code == 200
        body = response.json()
        assert body["success"] is True
        assert "number" in body["order"]

class TestGetOrder:

    @allure.title('Получение заказов юзера с токеном')
    def test_get_orders_auth_user_200(self, create_user):
        with allure.step('Отправка get запроса на получение заказов юзера с токеном'):
            token = create_user["response"].json().get("accessToken")
            OrderApi.create_order(Ingredients.VALID, auth=token)
            response = OrderApi.get_user_order(auth=token)
            
            assert response.status_code == 200
            orders = response.json()["orders"]
            assert len(orders) > 0
            assert orders[0]["ingredients"] == Ingredients.VALID["ingredients"]

    @allure.title('Получение заказов юзера без токена')
    def test_get_orders_auth_user_401(self):
        with allure.step('Отправка get запроса на получение заказов юзера без токена'):
            OrderApi.create_order(Ingredients.VALID)
            response = OrderApi.get_user_order()
            
            assert response.status_code == 401
            assert response.json() == AnswerMessage.NO_AUTH_USER
