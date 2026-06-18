import allure
import requests

from data.urls import (
    BASE_URL,
    LOGIN_USER
)


@allure.title('Логин существующего пользователя')
def test_login_existing_user(create_user):
    user_data, _ = create_user

    response = requests.post(
        f'{BASE_URL}{LOGIN_USER}',
        json={
            "email": user_data['email'],
            "password": user_data['password']
        }
    )

    assert response.status_code == 200


@allure.title('Логин с неверными данными')
def test_login_with_invalid_credentials():
    response = requests.post(
        f'{BASE_URL}{LOGIN_USER}',
        json={
            "email": "wrong@mail.ru",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401
    