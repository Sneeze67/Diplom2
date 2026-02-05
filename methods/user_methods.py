import requests
import pytest
import allure
import json
import urls
class UserMethods:
    @allure.step("Зарегистрировать пользователя с заданными данными")
    def register(self,register_data = {}):
        payload = register_data
        response = requests.post(urls.REGISTER_URL, data=payload)
        result = {"status_code": response.status_code,
                  "response_body":response.json() if response.content else None}
        return result
    @allure.step("Удалить пользователя")
    def delete_user(self,token):
        payload = {'Authorization': token}
        requests.delete(urls.USER_URL, headers=payload)
    @allure.step('Изменить информацию пользователя')
    def patch_user(self,payload,token = ''):
        response = requests.patch(urls.USER_URL,data= payload,headers={"Authorization":token})
        result = {"status_code":response.status_code,
                  "response_body": response.json()if response.content else None}
        return result

