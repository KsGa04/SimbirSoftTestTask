import pytest
import allure
import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core.os_manager import ChromeType
from pages.form_fields_page import FormFieldsPage
from utilities.helpers import generate_invalid_emails, generate_xss_payloads, generate_sql_injection_payloads
from utilities.logger import setup_logging, get_logger

setup_logging()
logger = get_logger("conftest")


@pytest.fixture
def driver():
    """Фикстура для инициализации драйвера с исправлением для Windows"""
    logger.info("Запуск Chrome драйвера")

    options = webdriver.ChromeOptions()

    # Базовые опции
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-extensions")
    options.add_argument("--disable-notifications")
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--disable-features=VizDisplayCompositor")
    options.add_argument("--disable-logging")
    options.add_argument("--log-level=3")

    # Headless режим в CI
    import os
    if os.getenv('CI') or os.getenv('HEADLESS'):
        options.add_argument("--headless=new")
        logger.info("Headless режим активирован")
    else:
        options.add_argument("--start-maximized")

    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    try:
        service = Service(ChromeDriverManager(chrome_type=ChromeType.GOOGLE).install())
        driver = webdriver.Chrome(service=service, options=options)

        driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

        logger.info("ChromeDriver успешно инициализирован")

    except Exception as e:
        logger.error(f"Ошибка инициализации ChromeDriver: {e}")
        logger.info("Пробуем альтернативный метод...")

        try:
            driver = webdriver.Chrome(options=options)
            logger.info("ChromeDriver запущен через альтернативный метод")
        except Exception as e2:
            logger.error(f"Альтернативный метод также не сработал: {e2}")
            raise

    # Настройки таймаутов
    driver.implicitly_wait(10)
    driver.set_page_load_timeout(30)
    driver.set_script_timeout(30)

    yield driver

    if hasattr(pytest, 'test_failed') and pytest.test_failed:
        logger.warning("Тест упал, сохраняю скриншот")
        try:
            allure.attach(
                driver.get_screenshot_as_png(),
                name="screenshot_on_failure",
                attachment_type=allure.attachment_type.PNG
            )
        except Exception as e:
            logger.error(f"Ошибка при сохранении скриншота: {e}")

    logger.info("Закрытие браузера")
    driver.quit()


@pytest.fixture
def form_page(driver):
    """Фикстура для инициализации страницы формы"""
    logger.info("Инициализация FormFieldsPage")
    page = FormFieldsPage(driver)
    page.open()
    return page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для определения упавших тестов и логирования"""
    outcome = yield
    rep = outcome.get_result()

    test_logger = get_logger(f"test_{item.name}")

    if rep.when == "call":
        if rep.failed:
            pytest.test_failed = True
            test_logger.error(f"Тест провален: {rep.longreprtext}")
        else:
            pytest.test_failed = False
            test_logger.info("Тест пройден успешно")


@pytest.fixture(params=generate_invalid_emails())
def invalid_email(request):
    return request.param


@pytest.fixture(params=generate_xss_payloads())
def xss_payload(request):
    return request.param


@pytest.fixture(params=generate_sql_injection_payloads())
def sql_payload(request):
    return request.param


@pytest.fixture
def valid_form_data():
    return {
        'name': 'Test User',
        'password': 'TestPass123',
        'drinks': ['Milk', 'Coffee'],
        'color': 'Yellow',
        'automation_opinion': 'yes',
        'email': 'test@example.com',
        'message': 'Test message'
    }