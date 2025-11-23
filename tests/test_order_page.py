import allure
from locators.order_page import OrderPageLocators
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.order_page import OrderPage


class TestOrderPage:

    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_when_create_new_order_complete_in_total_counter_increases(self, driver):
        login_page = LoginPage(driver)
        login_page.get_driver_signed_in()

        with allure.step("Переход на страницу заказов для получения значения счетчика «Выполнено за всё время»"):
            order_page = OrderPage(driver)
            order_page.open_feed_page()
            all_orders_count_initially = order_page.get_quantity_order_all_time()

        home_page = HomePage(driver)
        home_page.make_order()

        with allure.step("Переход на страницу заказов и получение значения счетчика «Выполнено за всё время»"):
            order_page = OrderPage(driver)
            order_page.open_feed_page()
            all_orders_count_finish = order_page.get_quantity_order_all_time()
        assert all_orders_count_finish > all_orders_count_initially

    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_when_create_new_order_complete_today_counter_increases(self, driver):
        login_page = LoginPage(driver)
        login_page.get_driver_signed_in()
        with allure.step("Переход на страницу заказов и получение значения счетчика «Выполнено за сегодня»"):
            order_page = OrderPage(driver)
            order_page.open_feed_page()
            today_orders_count_initially = order_page.get_quantity_order_today()

        home_page = HomePage(driver)
        home_page.make_order()

        with allure.step("Переход на страницу заказов и получение значения счетчика «Выполнено за сегодня»"):
            order_page = OrderPage(driver)
            order_page.open_feed_page()
            today_orders_count_finish = order_page.get_quantity_order_today()
        assert today_orders_count_finish > today_orders_count_initially

    @allure.title("После оформления заказа его номер появляется в разделе «В работе»")
    def test_after_placing_an_order_its_number_appears_in_the_InProgress_section(self, driver):
        login_page = LoginPage(driver)
        login_page.get_driver_signed_in()

        home_page = HomePage(driver)
        home_page.make_order()

        order_number = home_page.get_order_number()

        with allure.step("Переход на страницу заказов и получаем значение заказов в работе"):
            order_page = OrderPage(driver)
            order_page.open_feed_page()
            method, locator = OrderPageLocators.ORDERS_IN_PROGRESS
            locator = locator.format(order_number)
            assert order_page.find_element((method, locator))
