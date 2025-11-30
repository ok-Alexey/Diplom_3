import allure
import time
from data.common import URLS
from locators.home_page import HomePageLocators
from pages.home_page import HomePage


class TestHomePage:

    @allure.title("Переход по клику на «Конструктор»")
    def test_click_on_the_constructor_button(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.click_constructor_button()
        assert URLS.HOME_URL == home_page.get_current_url()

    @allure.title("Переход по клику на раздел «Лента заказов»")
    def test_click_on_the_order_feed_section(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.click_feed_button()
        assert URLS.ORDER_FEED == home_page.get_current_url()

    @allure.title("После клика по ингредиенту, появляется всплывающее окно с деталями")
    def test_click_on_ingredient_pop_up_window_with_details_appears(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.click_ingredient()
        assert home_page.check_modal_ingredients_details()

    @allure.title("После клика по крестику всплывающее окно закрывается")
    def test_after_click_on_cross_pop_up_window_closes(self, driver):
        home_page = HomePage(driver)
        home_page.open_home_page()
        home_page.click_ingredient()
        assert home_page.click_ingredient_details_modal_close_button()

    @allure.title("Количество ингредиентов на счётчике увеличивается, после добавления ингредиента в заказ")
    def test__number_of_ingredients_on_counter_increases_after_adding_an_ingredient_to_order(self, driver):
        home_page = HomePage(driver)
        
        home_page.open_home_page()
        initial_value = home_page.get_price_ingredients_future_order()

        source_element = home_page.get_ingredient_element()
        destination_element = home_page.get_order_basket_element()
        home_page.move_an_element(source_element, destination_element)

        home_page.main_page_loading_wait()

        finish_value = home_page.get_price_ingredients_future_order()
        assert initial_value < finish_value

    