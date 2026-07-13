import pytest

from helpers.api_methods import UserMethods
from helpers.user_generator import generate_user_data

from data.urls import (
    BASE_URL,
    REGISTER_USER,
    DELETE_USER
)
from helpers.api_methods import UserMethods

@pytest.fixture
def create_user():
    user_data = generate_user_data()

    response = UserMethods.create_user(user_data)

    access_token = response.json()['accessToken']

    yield user_data, access_token

    UserMethods.delete_user(access_token)
