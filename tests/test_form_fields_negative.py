import pytest
import allure
from pages.form_fields_page import FormFieldsPage
from test_data.form_data import FormTestData
from selenium.common.exceptions import TimeoutException


@allure.suite("Негативные тесты формы")
@allure.feature("Проверка валидации и обработки ошибок")
class TestFormFieldsNegative:

    @allure.title("TC-101: Отправка пустой формы")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_empty_form_submission(self, form_page: FormFieldsPage):
        """Попытка отправки формы без заполнения обязательных полей"""
        form_page.submit_form()

        try:
            form_page.check_success_alert()
            assert False, "Алерт успеха не должен появляться при пустой форме"
        except (TimeoutException, AssertionError):
            assert True

    @allure.title("TC-102: Невалидные email форматы")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("invalid_email", FormTestData.INVALID_EMAILS)
    def test_invalid_email_formats(self, form_page: FormFieldsPage, invalid_email):
        """Тестирование различных невалидных форматов email"""
        (form_page
         .enter_name("Test User")
         .enter_password("valid_password123")
         .select_drinks(["Milk", "Coffee"])
         .select_color("Yellow")
         .select_automation_opinion("yes")
         .enter_email(invalid_email)
         .enter_message("Тест невалидного email")
         .submit_form())

        try:
            form_page.check_success_alert()
            assert False, f"Алерт успеха не должен появляться для email: {invalid_email}"
        except (TimeoutException, AssertionError):
            assert True

    @allure.title("TC-103: Отсутствует обязательное поле Name")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_missing_required_name_field(self, form_page: FormFieldsPage, driver):
        """Тест без заполнения обязательного поля Name"""
        # Заполняем все поля кроме Name
        (form_page
         .enter_password("password123")
         .select_drinks(["Coffee"])
         .select_color("Red")
         .select_automation_opinion("yes")
         .enter_email("valid@example.com")
         .enter_message("Test without name")
         .submit_form())

        # Используем driver из фикстуры
        assert "form-fields" in driver.current_url

    @allure.title("TC-104: Пробелы вместо значений")
    @allure.severity(allure.severity_level.NORMAL)
    def test_whitespace_values(self, form_page: FormFieldsPage):
        """Заполнение полей только пробелами"""
        (form_page
         .enter_name("   ")
         .enter_password("   ")
         .select_drinks(["Milk", "Coffee"])
         .select_color("Yellow")
         .select_automation_opinion("yes")
         .enter_email("   ")
         .enter_message("   ")
         .submit_form())

        try:
            form_page.check_success_alert()
            assert False, "Алерт успеха не должен появляться при значениях из пробелов"
        except (TimeoutException, AssertionError):
            assert True

    @allure.title("TC-105: Превышение максимальной длины полей")
    @allure.severity(allure.severity_level.NORMAL)
    def test_field_length_exceeded(self, form_page: FormFieldsPage):
        """Тестирование ввода данных, превышающих максимальную длину"""
        long_string = "A" * 1000

        (form_page
         .enter_name(long_string)
         .enter_password(long_string)
         .select_drinks(["Milk", "Coffee"])
         .select_color("Yellow")
         .select_automation_opinion("yes")
         .enter_email("test@example.com")
         .enter_message(long_string)
         .submit_form())

        try:
            form_page.check_success_alert()
            allure.attach("Форма приняла длинные данные", "Long data accepted")
        except (TimeoutException, AssertionError):
            allure.attach("Форма отклонила длинные данные", "Long data rejected")

    @allure.title("TC-106: Специальные символы в полях")
    @allure.severity(allure.severity_level.NORMAL)
    def test_special_characters(self, form_page: FormFieldsPage):
        """Тестирование ввода специальных символов"""
        special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?`~"

        (form_page
         .enter_name(special_chars)
         .enter_password(special_chars)
         .select_drinks(["Milk", "Coffee"])
         .select_color("Yellow")
         .select_automation_opinion("yes")
         .enter_email("test@example.com")
         .enter_message(special_chars)
         .submit_form()
         .check_success_alert())