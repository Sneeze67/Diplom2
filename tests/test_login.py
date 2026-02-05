import pytest
import allure
from methods.user_methods import UserMethods
from methods.login_methods import LoginMethods
from data import UserData,ErrorMessages

class TestLogin:
    @allure.title("Успешная авторизация")
    def test_login(self, generate_random_user_string):
        user = UserMethods()
        login = LoginMethods()
        register_data = generate_random_user_string
        register_result = user.register(register_data)
        del register_data["name"]
        final_result = login.login_with_given_credentials(register_data)
        user.delete_user(register_result["response_body"]["accessToken"])
        assert final_result["status_code"] == 200
        assert final_result["response_body"]["user"] == register_result["response_body"]["user"]
        assert "accessToken" in final_result["response_body"] and final_result.get("response_body", {}).get("accessToken")
        assert "refreshToken" in final_result["response_body"] and final_result.get("response_body", {}).get("refreshToken")
    @allure.title("Попытка авторизоваться с неправильным логином или паролем")
    @pytest.mark.parametrize("changed_field",UserData.register_fields[:-1])
    def test_login_with_one_incorrect_field(self,generate_random_user_string,changed_field):
        user = UserMethods()
        login = LoginMethods()
        register_data = generate_random_user_string
        register_result = user.register(register_data)
        register_data[changed_field] = '1234'
        final_result = login.login_with_given_credentials(register_data)
        user.delete_user(register_result["response_body"]["accessToken"])
        assert final_result["status_code"] == 401
        assert final_result["response_body"] == ErrorMessages.missing_required_field_login