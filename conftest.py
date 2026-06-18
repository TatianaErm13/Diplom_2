import pytest
import requests

from data.urls import (
    BASE_URL,
    REGISTER_USER,
    DELETE_USER
)
from helpers.user_generator import generate_user_data


@pytest.fixture
def create_user():
    user_data = generate_user_data()

    response = requests.post(
        f'{BASE_URL}{REGISTER_USER}',
        json=user_data
    )

    access_token = response.json()['accessToken']

    yield user_data, access_token

    requests.delete(
        f'{BASE_URL}{DELETE_USER}',
        headers={
            'Authorization': access_token
        }
    )
    