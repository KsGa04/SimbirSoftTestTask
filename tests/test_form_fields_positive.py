import pytest
import allure
from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

from pages.form_fields_page import FormFieldsPage
from test_data.form_data import FormTestData


@allure.suite("Позитивные тесты формы")
@allure.feature("Успешное заполнение и отправка формы")
class TestFormFieldsPositive:

    @allure.title("TC-001: Основной позитивный сценарий - заполнение всех полей")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_complete_form_submission(self, form_page: FormFieldsPage):
        """Основной тест по ТЗ: заполнение всех полей и проверка успешной отправки"""
        (form_page
         .enter_name("Test User")
         .enter_password("secure_password123")
         .select_drinks(["Milk", "Coffee"])
         .select_color("Yellow")
         .select_automation_opinion("yes")
         .enter_email("name@example.com")
         .fill_message_based_on_tools()
         .submit_form()
         .check_success_alert())

        analysis_result = form_page.analyze_automation_tools()

        # Дополнительные проверки
        assert analysis_result["count"] > 0, "Должен быть хотя бы один инструмент автоматизации"
        assert len(analysis_result["longest_tool"]) > 0, "Должен быть найден самый длинный инструмент"

    @allure.title("TC-002: Разные комбинации напитков")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("drinks", [
        ["Milk"],
        ["Coffee"],
        ["Milk", "Coffee"]
    ])
    def test_different_drink_combinations(self, form_page: FormFieldsPage, drinks):
        """Тестирование различных комбинаций выбора напитков"""
        (form_page
         .enter_name("Test User")
         .enter_password("valid_password123")
         .select_drinks(drinks)
         .select_color("Red")
         .select_automation_opinion("yes")
         .enter_email("test@example.com")
         .enter_message("Тест разных напитков")
         .submit_form()
         .check_success_alert())

    @allure.title("TC-003: Все возможные цвета")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("color", ["Red", "Blue", "Yellow", "Green", "#FFC0CB"])
    def test_all_colors(self, form_page: FormFieldsPage, color):
        """Тестирование выбора каждого доступного цвета"""
        (form_page
         .enter_name("Test User")
         .enter_password("valid_password123")
         .select_drinks(["Milk"])
         .select_color(color)
         .select_automation_opinion("yes")
         .enter_email("test@example.com")
         .enter_message(f"Тест цвета {color}")
         .submit_form()
         .check_success_alert())

    @allure.title("TC-004: Все варианты отношения к автоматизации")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("opinion", ["yes", "no", "undecided"])
    def test_all_automation_opinions(self, form_page: FormFieldsPage, opinion):
        """Тестирование всех вариантов ответа на вопрос об автоматизации"""
        (form_page
         .enter_name("Test User")
         .enter_password("valid_password123")
         .select_drinks(["Coffee"])
         .select_color("Blue")
         .select_automation_opinion(opinion)
         .enter_email("test@example.com")
         .enter_message(f"Тест мнения: {opinion}")
         .submit_form()
         .check_success_alert())

    @allure.title("TC-005: Граничные значения для полей ввода")
    @allure.severity(allure.severity_level.NORMAL)
    def test_boundary_values(self, form_page: FormFieldsPage):
        """Тестирование граничных значений для полей Name и Password"""
        (form_page
         .enter_name("A" * 50)
         .enter_password("P" * 20)
         .select_drinks(["Milk", "Coffee"])
         .select_color("Green")
         .select_automation_opinion("yes")
         .enter_email("test@example.com")
         .enter_message("Тест граничных значений")
         .submit_form()
         .check_success_alert())

    @allure.title("TC-006: Валидные email форматы")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("email", [
        "test@example.com",
        "user.name@domain.co.uk",
        "test+tag@example.org"
    ])
    def test_valid_email_formats(self, form_page: FormFieldsPage, email):
        """Тестирование различных валидных форматов email"""
        (form_page
         .enter_name("Test User")
         .enter_password("valid_password123")
         .select_drinks(["Milk", "Coffee"])
         .select_color("Yellow")
         .select_automation_opinion("yes")
         .enter_email(email)
         .enter_message("Тест валидных email")
         .submit_form()
         .check_success_alert())

    @allure.title("TC-007: Проверка точного подсчета инструментов")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_accurate_tools_count(self, form_page: FormFieldsPage):
        """Проверка точности подсчета инструментов автоматизации"""
        form_page.fill_message_based_on_tools()

        analysis_result = form_page.analyze_automation_tools()

        tools_items = form_page.find_elements(form_page.AUTOMATION_TOOLS_LIST)
        actual_count = len(tools_items)

        assert analysis_result["count"] == actual_count, \
            f"Ожидалось {actual_count} инструментов, но подсчитано {analysis_result['count']}"

        actual_tools = [tool.text.strip() for tool in tools_items]
        actual_longest = max(actual_tools, key=len) if actual_tools else ""

        assert analysis_result["longest_tool"] == actual_longest, \
            f"Ожидался инструмент '{actual_longest}', но найден '{analysis_result['longest_tool']}'"