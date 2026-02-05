import pytest
import allure
from methods.user_methods import UserMethods
from data import UserData,ErrorMessages

class TestUser:
    @allure.title("Успешное создание пользователя")
    def test_create_user(self, generate_random_user_string):
        user = UserMethods()
        register_data = generate_random_user_string
        result = user.register(register_data)
        assert result["status_code"] == 200
        assert result.get("response_body", {}).get("success")
        assert "accessToken" in result["response_body"] and result.get("response_body", {}).get("accessToken")
        assert "refreshToken" in result["response_body"] and result.get("response_body", {}).get("refreshToken")
        assert result["response_body"]["user"]["email"] == register_data["email"]
        assert result["response_body"]["user"]["name"] == register_data["name"]
        user.delete_user( result["response_body"]["refreshToken"])
    @allure.title("Попытка создать уже существующего пользователя")
    def test_create_already_existing_user(self, generate_random_user_string):
        user = UserMethods()
        register_data = generate_random_user_string
        first_request = user.register(register_data)
        result = user.register(register_data)
        assert result["response_body"] == ErrorMessages.user_already_exists
        user.delete_user(first_request["response_body"]["refreshToken"])
    @allure.title("Попытка создать пользователя без одного поля")
    @pytest.mark.parametrize("deleted_field",UserData.register_fields)
    def test_register_without_one_field(self,generate_random_user_string, deleted_field):
        user = UserMethods()
        register_data = generate_random_user_string
        del register_data[deleted_field]
        result = user.register(register_data)
        assert result["status_code"] == 403
        assert result["response_body"] == ErrorMessages.missing_required_field_register
    @allure.title("Изменить данные пользователя с авторизацией")
    @pytest.mark.parametrize("changed_field",UserData.register_fields)
    def test_change_user_data(self,generate_random_user_string,changed_field, generate_random_string):
        user = UserMethods()
        register_data = generate_random_user_string
        register_result = user.register(register_data)
        new_value = generate_random_string
        patch_data = {changed_field:new_value}
        result = user.patch_user(patch_data, register_result.get("response_body",{}).get("accessToken"))
        user.delete_user(register_result["response_body"]["accessToken"])
        assert result["status_code"] == 200
        assert result.get("response_body", {}).get("success")
        assert result.get("response_body", {}).get("user")
        if changed_field == "email" or changed_field == "name":
            assert result.get("response_body", {}).get("user",{}).get(changed_field) == new_value
    @allure.title("Изменить данные пользователя без авторизации")
    @pytest.mark.parametrize("changed_field",UserData.register_fields)
    def test_change_user_data(self,changed_field, generate_random_string):
        user = UserMethods()
        patch_data = {changed_field:generate_random_string}
        result = user.patch_user(patch_data)
        assert result["status_code"] == 401
        assert result["response_body"] == ErrorMessages.unathorized_error


