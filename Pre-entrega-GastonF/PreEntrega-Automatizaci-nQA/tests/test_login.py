from pages.login_page import LoginPage
import pytest
from utils.reader import read_users_csv

@pytest.mark.parametrize(
        "data", read_users_csv())
def test_login(driver,data):
    login_page = LoginPage(driver)

    driver.get("https://www.saucedemo.com/")

    login_page.login(data["usuario"],data["password"])

    if data["tipo_usuario"] == "user_ok":
        assert "/inventory.html" in driver.current_url
    elif data["tipo_usuario"] == "user_error":
        assert login_page.get_error_message() == "Epic sadface: Username and password do not match any user in this service"