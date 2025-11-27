import time

import allure
from selenium.webdriver.support.wait import WebDriverWait

from locators.home_page import HomePageLocators
from .base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains


class HomePage(BasePage):
    @allure.step("Кликнуть по кнопке Конструктор")
    def click_constructor_button(self):
        self.click_to_element(HomePageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Кликнуть по кнопке Лента заказов")
    def click_feed_button(self):
        self.click_to_element(HomePageLocators.FEED_BUTTON)

    @allure.step("Кликнуть по ингредиенту")
    def click_ingredient(self):
        self.click_to_element(HomePageLocators.INGREDIENT)
        return True

    @allure.step("Найти модальное окно детали ингредиента")
    def check_modal_ingredients_details(self):
        return self.find_element(HomePageLocators.INGREDIENT_DETAILS_MODAL)

    @allure.step("Кликнуть по закрытию модального окна ингредиента")
    def click_ingredient_details_modal_close_button(self):
        self.click_to_element(HomePageLocators.INGREDIENT_DETAILS_MODAL_CLOSE_BUTTON)
        return True

    @allure.step("Получить стоимость ингредиентов в будущем заказе")
    def get_price_ingredients_future_order(self):
        return int(self.get_text(HomePageLocators.ORDER_BASKET_TOTAL_COUNT))

    @allure.step("Cделать заказ на главной странице")
    def make_order(self):
        self.open_home_page()
        self.main_page_loading_wait()
        source_element = self.find_element(HomePageLocators.INGREDIENT)
        destination_element = self.find_element(HomePageLocators.ORDER_BASKET)
        self.move_an_element(source_element, destination_element)

        self.main_page_loading_wait()

        self.click_to_element(HomePageLocators.ORDER_MAKE_BUTTON)

        self.main_page_loading_wait()

        self.wait_element_to_be_clickable(HomePageLocators.ORDER_NUMBER_DONE)



    @allure.step('Дождаться загрузки страницы')
    def main_page_loading_wait(self):
        self.wait_for_element_hide(HomePageLocators.OVERLAY)

    @allure.step("Возврат элемента ингредиента")
    def get_ingredient_element(self):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((HomePageLocators.INGREDIENT)))


    @allure.step("Возвращат элемента корзины заказа")
    def get_order_basket_element(self):
        return WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(HomePageLocators.ORDER_BASKET))


    @allure.step("Выполнить drag‑and‑drop элемента source на target")
    def drag_and_drop(self, source, target):
        ActionChains(self.driver)\
            .drag_and_drop(source, target)\
            .perform()


    @allure.step("Проверить, что ингредиент появился в корзине")
    def is_ingredient_in_basket(self):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located((HomePageLocators.INGREDIENT_IN_BASKET)))
        return True
        
    