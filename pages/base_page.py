import os
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import allure
import time
from utilities.logger import get_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
        self.actions = ActionChains(driver)
        self.logger = get_logger(self.__class__.__name__)

    @allure.step("Найти элемент по локатору: {locator}")
    def find_element(self, locator):
        self.logger.debug(f"Поиск элемента: {locator}")
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            self.logger.debug(f"Элемент найден: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Элемент не найден: {locator}")
            raise

    @allure.step("Найти элементы по локатору: {locator}")
    def find_elements(self, locator):
        self.logger.debug(f"Поиск элементов: {locator}")
        try:
            elements = self.wait.until(EC.presence_of_all_elements_located(locator))
            self.logger.debug(f"Найдено элементов: {len(elements)}")
            return elements
        except TimeoutException:
            self.logger.error(f"Элементы не найдены: {locator}")
            return []

    @allure.step("Найти видимый элемент по локатору: {locator}")
    def find_visible_element(self, locator):
        self.logger.debug(f"Поиск видимого элемента: {locator}")
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            self.logger.debug(f"Видимый элемент найден: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Видимый элемент не найден: {locator}")
            raise

    @allure.step("Найти кликабельный элемент по локатору: {locator}")
    def find_clickable_element(self, locator):
        self.logger.debug(f"Поиск кликабельного элемента: {locator}")
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            self.logger.debug(f"Кликабельный элемент найден: {locator}")
            return element
        except TimeoutException:
            self.logger.error(f"Кликабельный элемент не найден: {locator}")
            raise

    @allure.step("Прокрутить к элементу: {locator}")
    def scroll_to_element(self, locator):
        self.logger.debug(f"Прокрутка к элементу: {locator}")
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', inline: 'center'});", element)
        self.logger.debug(f"Прокрутка к элементу выполнена: {locator}")

    @allure.step("Кликнуть по элементу: {locator}")
    def click(self, locator):
        self.logger.info(f"Клик по элементу: {locator}")
        self.scroll_to_element(locator)
        element = self.find_clickable_element(locator)
        element.click()
        self.logger.debug(f"Клик выполнен: {locator}")

    @allure.step("Кликнуть по элементу с помощью JavaScript: {locator}")
    def js_click(self, locator):
        self.logger.info(f"JS клик по элементу: {locator}")
        element = self.find_element(locator)
        self.driver.execute_script("arguments[0].click();", element)
        self.logger.debug(f"JS клик выполнен: {locator}")

    @allure.step("Ввести текст '{text}' в элемент: {locator}")
    def type_text(self, locator, text):
        self.logger.info(f"Ввод текста в {locator}: {text}")
        element = self.find_element(locator)
        element.clear()
        element.send_keys(text)
        self.logger.debug(f"Текст введен в {locator}")

    @allure.step("Сделать скриншот: {name}")
    def take_screenshot(self, name):
        self.logger.info(f"Создание скриншота: {name}")
        screenshot_dir = "reports/screenshots"
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)

        screenshot_path = f"{screenshot_dir}/{name}.png"
        self.driver.save_screenshot(screenshot_path)
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name=name,
            attachment_type=allure.attachment_type.PNG
        )
        self.logger.info(f"Скриншот сохранен: {screenshot_path}")

    @allure.step("Проверить видимость элемента: {locator}")
    def is_visible(self, locator):
        try:
            element = self.find_visible_element(locator)
            return element.is_displayed()
        except TimeoutException:
            return False

    @allure.step("Очистить поле: {locator}")
    def clear_field(self, locator):
        self.logger.info(f"Очистка поля: {locator}")
        element = self.find_element(locator)
        element.clear()
        self.logger.debug(f"Поле очищено: {locator}")