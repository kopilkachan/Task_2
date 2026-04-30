import pytest
from api.user_api import UserApi
from helpers import email_pass_name_random

@pytest.fixture
def create_user():
    user_data = email_pass_name_random()
    response = UserApi.create_user(user_data)
    
    yield {"response": response, "user_data": user_data}
    
    token = response.json().get('accessToken')
    if token:
        UserApi.delete_user(token)
