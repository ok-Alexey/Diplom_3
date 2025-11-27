
import time
import allure
from data.common import URLS
from locators.home_page import HomePageLocators
from locators.login_page import LoginPageLocators
from pages.base_page import BasePage

class LoginPage(BasePage):
    @allure.step('Заполнить поле "email"')
    def set_email(self, email):
        self.set_text(LoginPageLocators.EMAIL_FIELD, email)

    @allure.step('Заполнить поле "Пароль"')
    def set_password(self, password):
        self.set_text(LoginPageLocators.PASSWORD_FIELD, password)

    @allure.step(f"Зайти на страницу {URLS.LOGIN_PAGE}")
    def open_login_page(self):
        self.open_url(URLS.LOGIN_PAGE)

    @allure.step('Дождаться загрузки страницы')
    def login_page_loading_wait(self):
        self.wait_for_element_hide(HomePageLocators.OVERLAY)

    @allure.step("Зайти в аккаунт пользователя")
    def to_login(self, user_data):
        self.open_login_page()
        email = user_data.get("email")
        password = user_data.get("password")
        self.set_email(email)
        self.set_password(password)
        self.login_page_loading_wait()
        
        self.click_to_element(LoginPageLocators.ENTER_BUTTON)
        

