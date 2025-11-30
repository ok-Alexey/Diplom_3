import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from data.common import URLS
from locators.home_page import HomePageLocators
from locators.order_page import OrderPageLocators


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть ссылку")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Получить текущий URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step(f"Открыть страницу {URLS.HOME_URL}")
    def open_home_page(self):
        self.open_url(URLS.HOME_URL)

    @allure.step("Кликнуть на элемент")
    def click_to_element(self, locator, seconds=15):
        element = WebDriverWait(self.driver, seconds).until(
            EC.element_to_be_clickable(locator)
        )
        element.click()

    @allure.step("Задержка времени для отображения элемента")
    def wait_element_visibility_of_element_located(self, locator, seconds=15):
        return WebDriverWait(self.driver, seconds).until(EC.visibility_of_element_located(locator))
    

    @allure.step("Задержка времени для кликабельности элемента")
    def wait_element_to_be_clickable(self, locator, seconds=15):
        return WebDriverWait(self.driver, seconds).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Поиск элемента по локатору")
    def find_element(self, locator, seconds=5):
        return self.wait_element_visibility_of_element_located(locator, seconds=seconds)

    @allure.step("Перенести элемент")
    def move_an_element(self, source_element, destination_element):
        js_script = """
         function createEvent(typeOfEvent) {
             var event = document.createEvent("CustomEvent");
             event.initCustomEvent(typeOfEvent, true, true, null);
             event.dataTransfer = {
                 data: {},
                 setData: function(key, value) {
                     this.data[key] = value;
                 },
                 getData: function(key) {
                     return this.data[key];
                 }
             };
             return event;
         }

         function dispatchEvent(element, event, transferData) {
             if (transferData !== undefined) {
                 event.dataTransfer = transferData;
             }
             if (element.dispatchEvent) {
                 element.dispatchEvent(event);
             } else if (element.fireEvent) {
                 element.fireEvent("on" + event.type, event);
             }
         }

         var source = arguments[0];
         var target = arguments[1];

         var dragStartEvent = createEvent('dragstart');
         dispatchEvent(source, dragStartEvent);

         var dropEvent = createEvent('drop');
         dispatchEvent(target, dropEvent, dragStartEvent.dataTransfer);

         var dragEndEvent = createEvent('dragend');
         dispatchEvent(source, dragEndEvent, dropEvent.dataTransfer);
         """

        self.driver.execute_script(js_script, source_element, destination_element)

    @allure.step("Получить текст элемента")
    def get_text(self, locator, seconds=3):
        element = self.find_element(locator, seconds)
        return element.text

    @allure.step("Ввод текста")
    def set_text(self, locator, text, seconds=3):
        element = self.find_element(locator, seconds)
        return element.send_keys(text)


    @allure.step('Подождать пока элемент не станет невидимым')
    def wait_for_element_hide(self, locator):
        WebDriverWait(self.driver, timeout=15).until(EC.invisibility_of_element_located(locator))
        return self.driver.find_element(*locator)


