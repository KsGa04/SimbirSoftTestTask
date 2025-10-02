from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage
import allure
import logging

logger = logging.getLogger(__name__)


class FormFieldsPage(BasePage):
    # ID селекторы
    NAME_INPUT = (By.ID, "name-input")
    EMAIL_INPUT = (By.ID, "email")
    MESSAGE_TEXTAREA = (By.ID, "message")
    SUBMIT_BUTTON = (By.ID, "submit-btn")
    AUTOMATION_SELECT = (By.ID, "automation")

    # CSS селекторы
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")

    # Напитки (чекбоксы)
    DRINK_WATER = (By.ID, "drink1")
    DRINK_MILK = (By.ID, "drink2")
    DRINK_COFFEE = (By.ID, "drink3")
    DRINK_WINE = (By.ID, "drink4")
    DRINK_CTRL_ALT_DELIGHT = (By.ID, "drink5")

    # Цвета (радиокнопки)
    COLOR_RED = (By.ID, "color1")
    COLOR_BLUE = (By.ID, "color2")
    COLOR_YELLOW = (By.ID, "color3")
    COLOR_GREEN = (By.ID, "color4")
    COLOR_PINK = (By.ID, "color5")  # #FFC0CB

    # XPath селекторы
    AUTOMATION_TOOLS_LIST = (By.XPATH, "//label[text()='Automation tools']/following-sibling::ul/li")
    FORM_TITLE = (By.XPATH, "//h1[text()='Form Fields']")
    REQUIRED_FIELD_TEXT = (By.XPATH, "//p[@class='red_txt' and contains(text(), 'Required')]")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://practice-automation.com/form-fields/"

    @allure.step("Открыть страницу с формой")
    def open(self):
        logger.info(f"Открываю страницу: {self.url}")
        self.driver.get(self.url)
        self.wait.until(EC.visibility_of_element_located(self.FORM_TITLE))
        logger.info("Страница формы успешно загружена")
        return self

    @allure.step("Заполнить поле Name: {name}")
    def enter_name(self, name):
        logger.info(f"Заполняю поле Name: {name}")
        self.type_text(self.NAME_INPUT, name)
        return self

    @allure.step("Заполнить поле Password: {password}")
    def enter_password(self, password):
        logger.info("Заполняю поле Password")
        self.type_text(self.PASSWORD_INPUT, password)
        return self

    @allure.step("Выбрать напитки: {drinks}")
    def select_drinks(self, drinks):
        logger.info(f"Выбираю напитки: {drinks}")
        drink_locators = {
            "Water": self.DRINK_WATER,
            "Milk": self.DRINK_MILK,
            "Coffee": self.DRINK_COFFEE,
            "Wine": self.DRINK_WINE,
            "Ctrl-Alt-Delight": self.DRINK_CTRL_ALT_DELIGHT
        }

        for drink in drinks:
            if drink in drink_locators:
                element = self.find_element(drink_locators[drink])
                # Используем JavaScript клик
                self.driver.execute_script("arguments[0].click();", element)
                logger.debug(f"Выбран напиток: {drink}")
        return self

    @allure.step("Выбрать цвет: {color}")
    def select_color(self, color):
        logger.info(f"Выбираю цвет: {color}")
        color_locators = {
            "Red": self.COLOR_RED,
            "Blue": self.COLOR_BLUE,
            "Yellow": self.COLOR_YELLOW,
            "Green": self.COLOR_GREEN,
            "#FFC0CB": self.COLOR_PINK
        }

        if color in color_locators:
            element = self.find_element(color_locators[color])
            # Используем JavaScript клик
            self.driver.execute_script("arguments[0].click();", element)
            logger.debug(f"Выбран цвет: {color}")
        return self

    @allure.step("Выбрать отношение к автоматизации: {option}")
    def select_automation_opinion(self, option):
        logger.info(f"Выбираю отношение к автоматизации: {option}")
        select = Select(self.find_element(self.AUTOMATION_SELECT))
        select.select_by_value(option)
        return self

    @allure.step("Заполнить поле Email: {email}")
    def enter_email(self, email):
        logger.info(f"Заполняю поле Email: {email}")
        self.type_text(self.EMAIL_INPUT, email)
        return self

    @allure.step("Заполнить поле Message: {text}")
    def enter_message(self, text):
        logger.info(f"Заполняю поле Message: {text}")
        self.type_text(self.MESSAGE_TEXTAREA, text)
        return self

    @allure.step("Анализировать инструменты автоматизации")
    def analyze_automation_tools(self):
        logger.info("Анализирую инструменты автоматизации")
        tools = self.find_elements(self.AUTOMATION_TOOLS_LIST)
        tools_list = [tool.text for tool in tools]
        tools_count = len(tools_list)
        longest_tool = max(tools_list, key=len) if tools_list else ""

        logger.info(f"Найдено инструментов: {tools_count}, самый длинный: {longest_tool}")
        return {
            "count": tools_count,
            "longest_tool": longest_tool,
            "tools_list": tools_list
        }

    @allure.step("Заполнить поле Message на основе анализа инструментов")
    def fill_message_based_on_tools(self):
        analysis = self.analyze_automation_tools()
        message = f"Total tools: {analysis['count']}. Longest tool name: {analysis['longest_tool']}"
        self.enter_message(message)
        return self

    @allure.step("Нажать кнопку Submit")
    def submit_form(self):
        logger.info("Нажимаю кнопку Submit")
        self.js_click(self.SUBMIT_BUTTON)
        return self

    @allure.step("Проверить успешную отправку формы")
    def check_success_alert(self):
        try:
            logger.info("Проверяю наличие алерта успеха")
            alert = self.wait.until(EC.alert_is_present())
            alert_text = alert.text
            alert.accept()

            logger.info(f"Получен текст алерта: {alert_text}")
            assert alert_text == "Message received!", \
                f"Ожидался текст 'Message received!', но получен: '{alert_text}'"
            return True
        except Exception as e:
            logger.error(f"Ошибка при проверке алерта: {e}")
            self.take_screenshot("alert_error")
            raise e

    @allure.step("Получить текст алерта")
    def get_alert_text(self):
        try:
            alert = self.wait.until(EC.alert_is_present())
            text = alert.text
            alert.accept()
            logger.info(f"Текст алерта: {text}")
            return text
        except Exception as e:
            logger.error(f"Не удалось получить текст алерта: {e}")
            return None

    @allure.step("Заполнить всю форму данными")
    def fill_complete_form(self, form_data):
        logger.info("Начинаю заполнение всей формы")
        return (self.enter_name(form_data['name'])
                .enter_password(form_data['password'])
                .select_drinks(form_data['drinks'])
                .select_color(form_data['color'])
                .select_automation_opinion(form_data['automation_opinion'])
                .enter_email(form_data['email'])
                .enter_message(form_data['message']))

    @allure.step("Получить количество инструментов автоматизации")
    def get_automation_tools_count(self):
        analysis = self.analyze_automation_tools()
        return analysis['count']

    @allure.step("Получить самый длинный инструмент автоматизации")
    def get_longest_automation_tool(self):
        analysis = self.analyze_automation_tools()
        return analysis['longest_tool']