import os
import platform
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import logging

logger = logging.getLogger(__name__)


class WindowsDriverManager:
    """Менеджер драйвера для Windows с исправлением проблем"""

    @staticmethod
    def get_driver():
        """Получить драйвер с исправлениями для Windows"""
        options = Options()

        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")
        options.add_argument("--log-level=3")
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--disable-features=VizDisplayCompositor")
        options.add_argument("--disable-logging")

        # В фикстуре driver добавьте:
        if os.getenv('CI') or os.getenv('HEADLESS'):
            options.add_argument("--headless=new")
            options.add_argument("--window-size=1920,1080")
            logger.info("Headless режим активирован")
        else:
            options.add_argument("--start-maximized")

        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)

        driver = None

        try:
            driver = webdriver.Chrome(options=options)
            logger.info("ChromeDriver найден в PATH")
            return driver
        except Exception as e:
            logger.warning(f"ChromeDriver не найден в PATH: {e}")

        try:
            possible_paths = [
                "C:\\Windows\\System32\\chromedriver.exe",
                "C:\\Program Files\\chromedriver\\chromedriver.exe",
                ".\\drivers\\chromedriver.exe",
                "chromedriver.exe"
            ]

            for path in possible_paths:
                if os.path.exists(path):
                    service = Service(path)
                    driver = webdriver.Chrome(service=service, options=options)
                    logger.info(f"ChromeDriver найден по пути: {path}")
                    return driver
        except Exception as e:
            logger.warning(f"Ручной поиск не удался: {e}")

        try:
            driver = webdriver.Chrome(options=options)
            logger.info("ChromeDriver запущен без явного service")
            return driver
        except Exception as e:
            logger.error(f"Все методы не сработали: {e}")
            raise

        return driver


def get_simple_driver():
    """Простой способ получить драйвер"""
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    # Для отладки - запускаем с браузером
    # options.add_argument("--headless=new")

    try:
        return webdriver.Chrome(options=options)
    except Exception as e:
        print(f"Ошибка: {e}")
        print("Убедитесь, что:")
        print("1. Установлен Chrome браузер")
        print("2. ChromeDriver доступен в PATH")
        print("3. Версии Chrome и ChromeDriver совместимы")
        raise