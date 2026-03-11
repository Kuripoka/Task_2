import pytest
from methods.auth_methods import AuthMethods
from helpers import generate_user_data, generate_email, generate_random_string


@pytest.fixture()
def create_and_delete_user():
    user_data = generate_user_data()
    response = AuthMethods().register_user(user_data)
    access_token = response.json().get('accessToken') if response.status_code == 200 else None
    refresh_token = response.json().get('refreshToken') if response.status_code == 200 else None
    yield {
        'email': user_data.get('email'),
        'password': user_data.get('password'),
        'name': user_data.get('name'),
        'accessToken': access_token,
        'refreshToken': refresh_token
    }
    if access_token:
        AuthMethods().delete_user(access_token)


@pytest.fixture()
def cleanup_user():
    tokens_to_delete = []
    yield tokens_to_delete.append
    for token in tokens_to_delete:
        AuthMethods().delete_user(token)


@pytest.fixture()
def patch_data(request):
    PATCH_DATA = {
        "change_email": {"email": generate_email()},
        "change_name": {"name": generate_random_string(10)},
        "change_password": {"password": generate_random_string(10)}
    }
    return PATCH_DATA[request.param]