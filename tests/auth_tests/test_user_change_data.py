import pytest
import data
import allure
from methods.auth_methods import AuthMethods

@allure.suite("Auth")
@allure.feature("Изменение данных пользователя")
class TestUserChangeData:
    
    @pytest.mark.parametrize("patch_data", ["change_email", "change_name", "change_password"], indirect=True)
    @allure.title("Изменение данных пользователя с авторизацией")
    def test_update_user_with_auth(self, create_and_delete_user, patch_data):
        user = create_and_delete_user
        access_token = user.get('accessToken')
        response = AuthMethods().update_user(access_token, patch_data)
        response_data = response.json()
        
        assert (response.status_code == 200 and
                response_data.get('success') is True and
                response_data.get('user') is not None)
    
    @pytest.mark.parametrize("patch_data", ["change_email", "change_name", "change_password"], indirect=True)
    @allure.title("Ошибка обновления данных без авторизации")
    def test_update_user_without_auth(self, patch_data):
        empty_token = ""
        response = AuthMethods().update_user(empty_token, patch_data)
        response_data = response.json()
        
        assert (response.status_code == 401 and
                response_data.get('success') is False and
                response_data.get('message') == "You should be authorised")
    
    
    @allure.title("Ошибка обновления электронного адреса на уже используемый")
    def test_update_user_already_used_email(self, create_and_delete_user):
        user = create_and_delete_user
        access_token = user.get('accessToken')
        patch_data = {"email": data.PERMANENT_TEST_USER["email"]}
        response = AuthMethods().update_user(access_token, patch_data)
        response_data = response.json()
        
        assert (response.status_code == 403 and
                response_data.get('success') is False and
                response_data.get('message') == "User with such email already exists")