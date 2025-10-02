import pytest
import allure
from pages.form_fields_page import FormFieldsPage


@allure.suite("Граничные тесты формы")
@allure.feature("Проверка граничных значений и крайних случаев")
class TestFormFieldsBoundary:

    @allure.title("TC-201: Минимальные допустимые значения")
    @allure.severity(allure.severity_level.NORMAL)
    def test_minimal_values(self, form_page: FormFieldsPage):
        """Тестирование минимально допустимых значений"""
        (form_page
         .enter_name("A")
         .enter_password("1")
         .select_drinks(["Milk"])
         .select_color("Yellow")
         .select_automation_opinion("yes")
         .enter_email("a@b.c")
         .enter_message("")
         .submit_form()
         .check_success_alert())

    @allure.title("TC-202: Максимальные допустимые значения")
    @allure.severity(allure.severity_level.NORMAL)
    def test_maximal_values(self, form_page: FormFieldsPage):
        """Тестирование максимально допустимых значений"""
        long_name = "A" * 100
        long_password = "B" * 50
        long_message = "C" * 500

        (form_page
         .enter_name(long_name)
         .enter_password(long_password)
         .select_drinks(["Water", "Milk", "Coffee", "Wine", "Ctrl-Alt-Delight"])
         .select_color("Yellow")
         .select_automation_opinion("yes")
         .enter_email("very.long.email.address@very.long.domain.name.com")
         .enter_message(long_message)
         .submit_form()
         .check_success_alert())

    @allure.title("TC-203: Пограничные значения длины полей")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("length", [1, 99, 100])
    def test_name_boundary_lengths(self, form_page: FormFieldsPage, length):
        """Тестирование пограничных значений длины поля Name"""
        name = "A" * length

        (form_page
         .enter_name(name)
         .enter_password("valid_password123")
         .select_drinks(["Milk", "Coffee"])
         .select_color("Yellow")
         .select_automation_opinion("yes")
         .enter_email("test@example.com")
         .enter_message(f"Тест длины имени: {length}")
         .submit_form()
         .check_success_alert())

    @allure.title("TC-204: Разные регистры в email")
    @allure.severity(allure.severity_level.NORMAL)
    def test_email_case_sensitivity(self, form_page: FormFieldsPage):
        """Тестирование различных регистров в email"""
        test_emails = [
            "TEST@EXAMPLE.COM",
            "Test@Example.com",
            "test@example.com"
        ]

        for email in test_emails:
            with allure.step(f"Тестирование email: {email}"):
                (form_page
                 .enter_name("Test User")
                 .enter_password("valid_password123")
                 .select_drinks(["Milk", "Coffee"])
                 .select_color("Yellow")
                 .select_automation_opinion("yes")
                 .enter_email(email)
                 .enter_message(f"Тест регистра email: {email}")
                 .submit_form()
                 .check_success_alert())