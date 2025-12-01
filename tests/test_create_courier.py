import pytest
import requests
import allure

from urls import API_URLS
from responses_text import RESPONSES_TEXT


class TestCreateCourier:
    @allure.title("Создание курьера: успешный ответ 201 и ok:true")
    def test_create_courier_success(self, fake_data, cleanup_courier):
        """Курьера можно создать, код 201 и ok: true."""
        with allure.step("Создание курьера через API"):
            response = requests.post(API_URLS.CREATE_COURIER_ENDPOINT, data=fake_data)
        assert response.status_code == 201
        assert response.json() == {"ok": True}

        with allure.step("Авторизация созданного курьера для получения id"):
            login_response = requests.post(
                API_URLS.LOGIN_COURIER_ENDPOINT,
                data={
                    "login": fake_data["login"],
                    "password": fake_data["password"],
                },
            )
        assert login_response.status_code == 200
        courier_id = login_response.json()["id"]

        # post-condition — сохраняем id для удаления в фикстуре
        cleanup_courier.append(courier_id)

    @allure.title("Создание курьера с уже существующим логином возвращает 409 и ошибку")
    def test_create_identical_couriers_returns_error(self, courier):
        """
        Нельзя создать двух одинаковых курьеров:
        второй запрос с тем же логином возвращает 409 и текст ошибки.
        """
        payload = {
            "login": courier["login"],
            "password": courier["password"],
            "firstName": courier["firstName"],
        }
        with allure.step("Попытка повторного создания курьера с тем же логином"):
            response = requests.post(API_URLS.CREATE_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 409
        assert response.json()["message"] == RESPONSES_TEXT.EXISTING_LOGIN_ERROR

    @allure.title(
        "Создание курьера без обязательных полей login/password возвращает 400 и ошибку"
    )
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_without_required_field_returns_error(
        self, fake_data, missing_field
    ):
        """
        Если одного из обязательных полей нет (login или password),
        возвращается 400 и соответствующая ошибка.
        """
        payload = fake_data.copy()
        payload.pop(missing_field)

        with allure.step(f"Попытка создать курьера без поля {missing_field}"):
            response = requests.post(API_URLS.CREATE_COURIER_ENDPOINT, data=payload)
        assert response.status_code == 400
        assert response.json()["message"] == RESPONSES_TEXT.NOT_ENOUGH_AUTH_DATA_ERROR