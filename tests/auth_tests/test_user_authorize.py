import pytest
import allure
from methods.auth_methods import AuthMethods

@allure.suite("Auth")
@allure.feature("Авторизация пользователя")
class TestUserAuthorize:
    @allure.title("Авторизация пользователя с правильными данными")
    def test_login_success(self, create_and_delete_user):
        user = create_and_delete_user
        response = AuthMethods().login_user(user.get('email'), user.get('password'))
        response_data = response.json()
        
        assert (response.status_code == 200 and
                response_data.get('success') is True and
                response_data.get('user') is not None and
                response_data.get('accessToken') is not None and
                response_data.get('refreshToken') is not None and
                response_data.get('user').get('email') == user.get('email') and
                response_data.get('user').get('name') == user.get('name'))
    
    @allure.title("Ошибка авторизации с неверным email")
    def test_login_wrong_email(self, create_and_delete_user):
        user = create_and_delete_user
        wrong_email = user.get('email').replace('@', '0@')
        response = AuthMethods().login_user(wrong_email, user.get('password'))
        response_data = response.json()
        
        assert (response.status_code == 401 and
                response_data.get('success') is False and
                response_data.get('message') == "email or password are incorrect")
    
    @allure.title("Ошибка авторизации с неверным паролем")
    def test_login_wrong_password(self, create_and_delete_user):
        user = create_and_delete_user
        wrong_password = user.get('password') + '0'
        response = AuthMethods().login_user(user.get('email'), wrong_password)
        response_data = response.json()
        
        assert (response.status_code == 401 and
                response_data.get('success') is False and
                response_data.get('message') == "email or password are incorrect")
