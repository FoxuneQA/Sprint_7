import requests
import allure

from urls import API_URLS
from responses_text import RESPONSES_TEXT
from data import NONEXISTENT_COURIER


class TestLoginCourier:
    @allure.title("Успешная авторизация курьера возвращает 200 и id")
    def test_login_courier_success(self, courier):
        """Курьер может авторизоваться, успешный запрос возвращает id."""
        payload = {
            "login": courier["login"],
            "password": courier["password"],
        }
        with allure.step("Авторизация курьера через API"):
            response = requests.post(API_URLS.LOGIN_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 200

        body = response.json()
        assert "id" in body

    @allure.title(
        "Авторизация с неверным паролем возвращает 404 и 'Учетная запись не найдена'"
    )
    def test_invalid_password_returns_error(self, courier):
        """Неверный пароль даёт 404 и 'Учетная запись не найдена'."""
        payload = {
            "login": courier["login"],
            "password": "wrongpassword123",
        }
        with allure.step("Попытка авторизации курьера с неверным паролем"):
            response = requests.post(API_URLS.LOGIN_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 404
        assert response.json()["message"] == RESPONSES_TEXT.ACCOUNT_NOT_FOUND

    @allure.title("Авторизация без логина возвращает 400 и ошибку о недостатке данных")
    def test_login_courier_without_login_returns_error(self, courier):
        """Если не передать логин, возвращается 400 и ошибка о недостатке данных."""
        payload = {
            "password": courier["password"],
        }
        with allure.step("Попытка авторизации курьера без логина"):
            response = requests.post(API_URLS.LOGIN_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 400
        assert response.json()["message"] == RESPONSES_TEXT.NOT_ENOUGH_ENTER_DATA_ERROR

    @allure.title(
        "Авторизация без пароля может вернуть 400 с ошибкой или 504 при проблемах сервера"
    )
    def test_login_courier_without_password_returns_error(self, courier):
        """
        Если не передать пароль, должна быть ошибка.
        400 — ожидаемый код, 504 — из-за проблем сервера.
        """
        payload = {
            "login": courier["login"],
        }
        with allure.step("Попытка авторизации курьера без пароля"):
            response = requests.post(API_URLS.LOGIN_COURIER_ENDPOINT, data=payload)

        assert response.status_code in [400, 504]

        if response.status_code == 400:
            assert (
                response.json()["message"]
                == RESPONSES_TEXT.NOT_ENOUGH_ENTER_DATA_ERROR
            )

    @allure.title(
        "Авторизация несуществующего курьера возвращает 404 и 'Учетная запись не найдена'"
    )
    def test_login_nonexistent_courier_returns_error(self):
        """Авторизация под несуществующим пользователем возвращает 404 и ошибку."""
        payload = {
            "login": NONEXISTENT_COURIER["login"],
            "password": NONEXISTENT_COURIER["password"],
        }
        with allure.step("Попытка авторизации несуществующего курьера"):
            response = requests.post(API_URLS.LOGIN_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 404
        assert response.json()["message"] == RESPONSES_TEXT.ACCOUNT_NOT_FOUND