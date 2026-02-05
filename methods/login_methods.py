import requests
import pytest
import allure
import json
import urls
class LoginMethods:
    @allure.step("Войти в систему с заданными данными")
    def login_with_given_credentials(self,login_data):
        payload = login_data
        response = requests.post(urls.LOGIN_URL, data=payload)
        result = {"status_code": response.status_code,
                  "response_body":response.json() if response.content else None}
        return result