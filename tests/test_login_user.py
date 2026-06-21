import allure

from helpers.api_methods import UserMethods


@allure.feature('Авторизация пользователя')
class TestLoginUser:

    @allure.title('Логин существующего пользователя')
    def test_login_existing_user(self, create_user):
        user_data, _ = create_user

        response = UserMethods.login_user(
            user_data['email'],
            user_data['password']
        )

        assert response.status_code == 200

    @allure.title('Логин с неверными данными')
    def test_login_with_invalid_credentials(self):
        response = UserMethods.login_user(
            'wrong@mail.ru',
            'wrongpassword'
        )

        assert response.status_code == 401
        