import pytest
import requests
import allure

from base.create_courier import (
    register_new_courier_and_return_login_password,
    generate_random_string,
)
from urls import API_URLS


@pytest.fixture
def courier():
    """Создаёт курьера перед тестом и удаляет после."""
    login, password, first_name = register_new_courier_and_return_login_password()

    with allure.step("Авторизация созданного курьера через API"):
        login_response = requests.post(
            API_URLS.LOGIN_COURIER_ENDPOINT,
            data={"login": login, "password": password},
        )
    assert login_response.status_code == 200
    new_courier_id = login_response.json()["id"]

    yield {
        "id": new_courier_id,
        "login": login,
        "password": password,
        "firstName": first_name,
    }

    with allure.step("Удаление курьера после теста через API"):
        delete_response = requests.delete(
            f"{API_URLS.DELETE_COURIER_ENDPOINT}{new_courier_id}"
        )
    assert delete_response.status_code == 200
    assert delete_response.json() == {"ok": True}


@pytest.fixture
def fake_data():
    """Возвращает случайные данные курьера для позитивного теста создания."""
    payload = {
        "login": generate_random_string(),
        "password": generate_random_string(),
        "firstName": generate_random_string(),
    }
    return payload


@pytest.fixture
def courier_without_del():
    """Создаёт курьера и НЕ удаляет его после — для теста удаления курьера."""
    login, password, first_name = register_new_courier_and_return_login_password()

    with allure.step("Авторизация курьера для последующего удаления через API"):
        login_response = requests.post(
            API_URLS.LOGIN_COURIER_ENDPOINT,
            data={"login": login, "password": password},
        )
    assert login_response.status_code == 200
    new_courier_id = login_response.json()["id"]

    yield {
        "id": new_courier_id,
        "login": login,
        "password": password,
        "firstName": first_name,
    }


@pytest.fixture
def cleanup_courier():
    """Список id курьеров, которые нужно удалить после теста."""
    courier_ids: list[int] = []

    yield courier_ids

    for courier_id in courier_ids:
        with allure.step(f"Удаление курьера {courier_id} через API"):
            delete_response = requests.delete(
                f"{API_URLS.DELETE_COURIER_ENDPOINT}{courier_id}"
            )
        assert delete_response.status_code == 200
        assert delete_response.json() == {"ok": True}