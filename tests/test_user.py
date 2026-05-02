from api.user_api import UserApi
import allure
from data import AnswerMessage
import pytest
from helpers import email_pass_name_random


class TestCreateUser:

    @allure.title('Создание юзера с валидными данными')
    def test_create_new_user_200(self):
        with allure.step('Подготовка данных пользователя'):
            user_data = email_pass_name_random()

        with allure.step('Отправка post запроса создания пользователя'):
            response = UserApi.create_user(user_data)

            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True
            assert body["user"]["email"] == user_data["email"]
            assert body["user"]["name"] == user_data["name"]
            assert "accessToken" in body
            assert "refreshToken" in body

        with allure.step('Удаление созданного пользователя'):
            token = body.get("accessToken")
            if token:
                UserApi.delete_user(token)

    @allure.title('Создание двух юзеров с одинаковыми данными')
    def test_create_user_ex_403(self, create_user):
        with allure.step('Отправка двух post запросов создния курьера'):
            payload = create_user["user_data"]
            response = UserApi.create_user(payload)

            assert response.status_code == 403 
            assert response.json() == AnswerMessage.EX_USER

    @allure.title('Создание юзеров без почты или пароля или имени')
    @pytest.mark.parametrize("data_remove", ["email", "password", "name"])
    def test_create_user_without_data_403(self, data_remove):
        with allure.step('Отправка post запроса создния юзера с неполным телом'):
            payload = email_pass_name_random()
            del payload[data_remove]
            response = UserApi.create_user(payload)

            assert response.status_code == 403 
            assert response.json() == AnswerMessage.MISS_DATA_REG


class TestLoginUser:

    @allure.title('Логин юзера с валидными данными')
    def test_login_user_ex_200(self, create_user):
        with allure.step('Отправка post запроса на вход'):
            user_data = create_user["user_data"]
            full_data = user_data.copy()
            del user_data["name"]
            response = UserApi.login_user(user_data)

            assert response.status_code == 200
            assert response.json()["success"] is True
            assert response.json()["user"]["email"] == full_data["email"]
            assert response.json()["user"]["name"] == full_data["name"]
            assert "accessToken" in response.json()
            assert "refreshToken" in response.json()

    @allure.title('Логин юзера с невалидными данными')
    def test_login_user_invalid_data(self):
        with allure.step('Отправка post запроса на вход'):
            payload = { 
            "email": "test-datsdaddcdssdd@yadex.ru",
            "password": "password"
            }
            response = UserApi.login_user(payload)

            assert response.status_code == 401
            assert response.json() == AnswerMessage.INCOR_DATA

class TestEditUser:

    @allure.title('Редактирование данных юзера с токеном')
    def test_edit_auth_user_all_data_200(self, create_user):
        with allure.step('Отправка pacth запроса изменения данных'):
            response = create_user["response"]
            token = response.json().get('accessToken') 
            payload = email_pass_name_random()
            reply = UserApi.edit_data_user(payload, token)

            login_data = payload.copy()
            del login_data["name"]
            login_reply = UserApi.login_user(login_data)

            assert reply.status_code == 200
            assert reply.json()["success"] is True
            assert reply.json()["user"]["email"] == payload["email"]
            assert reply.json()["user"]["name"] == payload["name"]
            assert login_reply.status_code == 200 # Тут логинимся с новыми данными для проверки пароля

    @allure.title('Редактирование данных юзера без токена')    
    def test_edit_no_auth_user_all_data_401(self):
        with allure.step('Отправка pacth запроса изменения данных'):    
            payload = email_pass_name_random()
            reply = UserApi.edit_data_user(payload)

            assert reply.status_code == 401
            assert reply.json() == AnswerMessage.NO_AUTH_USER
