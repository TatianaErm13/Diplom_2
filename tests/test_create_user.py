import allure
import requests

from data.urls import (
    BASE_URL,
    REGISTER_USER,
    DELETE_USER
)
from helpers.user_generator import generate_user_data


@allure.title('Создание уникального пользователя')
def test_create_unique_user():
    user_data = generate_user_data()

    response = requests.post(
        f'{BASE_URL}{REGISTER_USER}',
        json=user_data
    )

    access_token = response.json()['accessToken']

    assert response.status_code == 200

    requests.delete(
        f'{BASE_URL}{DELETE_USER}',
        headers={
            'Authorization': access_token
        }
    )


@allure.title('Создание уже существующего пользователя')
def test_create_existing_user():
    user_data = generate_user_data()

    first_response = requests.post(
        f'{BASE_URL}{REGISTER_USER}',
        json=user_data
    )

    access_token = first_response.json()['accessToken']

    response = requests.post(
        f'{BASE_URL}{REGISTER_USER}',
        json=user_data
    )

    assert response.status_code == 403

    requests.delete(
        f'{BASE_URL}{DELETE_USER}',
        headers={
            'Authorization': access_token
        }
    )


@allure.title('Создание пользователя без обязательного поля')
def test_create_user_without_required_field():
    user_data = generate_user_data()

    del user_data['email']

    response = requests.post(
        f'{BASE_URL}{REGISTER_USER}',
        json=user_data
    )

    assert response.status_code == 403
    