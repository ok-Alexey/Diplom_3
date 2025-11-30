import allure
from helpers.user import UserHelps
from pages.login_page import LoginPage
from pages.order_page import OrderPage
from pages.home_page import HomePage
from locators.order_page import OrderPageLocators
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class TestOrderPage:
    def get_signed_in_driver(self, driver):
        """
        Сценарий: создать пользователя и авторизоваться.
        Возвращает: данные пользователя.
        """
        user_helps = UserHelps()
        user_data = user_helps.data_random_new_user_account()


        login_page = LoginPage(driver)
        login_page.to_login(user_data)

        return user_data

    @allure.title("При создании нового заказа счётчик «Выполнено за всё время» увеличивается")
    def test_when_create_new_order_complete_in_total_counter_increases(self, driver):
        user_data = self.get_signed_in_driver(driver)

        with allure.step("Переход на страницу заказов для получения значения счетчика «Выполнено за всё время»"):
            order_page = OrderPage(driver)
            order_page.open_feed_page()
            home_page = HomePage(driver)
            home_page.main_page_loading_wait()
            all_orders_count_initially = order_page.get_quantity_order_all_time()

        home_page = HomePage(driver) # Создать новый заказ
        home_page.main_page_loading_wait()
        home_page.wait_element_visibility_of_element_located(OrderPageLocators.COUNTER_DONE_ALL_TIME)
        home_page.make_order()

        with allure.step("Переход на страницу заказов и получение значения счетчика «Выполнено за всё время»"):
            order_page = OrderPage(driver)
            order_page.open_feed_page()
            home_page = HomePage(driver)
            home_page.main_page_loading_wait()
            all_orders_count_finish = order_page.get_quantity_order_all_time()
        assert all_orders_count_finish > all_orders_count_initially

    @allure.title("При создании нового заказа счётчик «Выполнено за сегодня» увеличивается")
    def test_when_create_new_order_complete_today_counter_increases(self, driver):
        user_data = self.get_signed_in_driver(driver)

        with allure.step("Переход на страницу заказов и получение значения счетчика «Выполнено за сегодня»"):
            order_page = OrderPage(driver)
            order_page.open_feed_page()
            home_page = HomePage(driver)
            home_page.main_page_loading_wait()
            today_orders_count_initially = order_page.get_quantity_order_today()

        home_page = HomePage(driver) # Создать новый заказ
        home_page.main_page_loading_wait()
        home_page.make_order()

        with allure.step("Переход на страницу заказов и получение значения счетчика «Выполнено за сегодня»"):
            order_page = OrderPage(driver)
            order_page.open_feed_page()
            home_page = HomePage(driver)
            home_page.main_page_loading_wait()
            today_orders_count_finish = order_page.get_quantity_order_today()
        assert today_orders_count_finish > today_orders_count_initially
    

    @allure.title("Номер оформленного заказа появляется в разделе «В работе»")
    def test_new_order_number_is_work_in_progress_success(self, driver):
        login_page = LoginPage(driver)
        login_page.get_driver_signed_in()

        home_page = HomePage(driver)
        home_page.make_order()

        order_number = home_page.get_order_number() 

        with allure.step("Получаем значение заказов в разделе «В работе»"):
            order_page = OrderPage(driver)
            order_page.open_feed_page()
            assert order_page.wait_element_visibility_of_element_located(OrderPageLocators.ORDERS_IN_PROGRESS)