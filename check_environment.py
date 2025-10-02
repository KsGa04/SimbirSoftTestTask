#!/usr/bin/env python3
"""
Диагностический скрипт для проверки окружения
"""

import sys
import os
import platform
import subprocess


def check_python():
    """Проверить версию Python"""
    print("=== ПРОВЕРКА PYTHON ===")
    print(f"Версия Python: {sys.version}")
    print(f"Платформа: {platform.platform()}")
    print(f"Архитектура: {platform.architecture()}")
    print()


def check_selenium():
    """Проверить установку Selenium"""
    print("=== ПРОВЕРКА SELENIUM ===")
    try:
        from selenium import __version__
        print(f"Selenium версия: {__version__}")
    except ImportError:
        print("❌ Selenium не установлен")
        return False
    except Exception as e:
        print(f"❌ Ошибка: {e}")
        return False
    print("✅ Selenium установлен")
    print()


def check_chrome():
    """Проверить наличие Chrome"""
    print("=== ПРОВЕРКА CHROME ===")
    try:
        if platform.system() == "Windows":
            # Проверяем Chrome на Windows
            paths = [
                "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
                "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe"
            ]
            chrome_path = None
            for path in paths:
                if os.path.exists(path):
                    chrome_path = path
                    break

            if chrome_path:
                result = subprocess.run([chrome_path, "--version"], capture_output=True, text=True)
                print(f"Chrome найден: {result.stdout.strip()}")
            else:
                print("❌ Chrome не найден в стандартных путях")
                return False
        else:
            # На других системах
            result = subprocess.run(["google-chrome", "--version"], capture_output=True, text=True)
            if result.returncode == 0:
                print(f"Chrome: {result.stdout.strip()}")
            else:
                print("❌ Chrome не найден")
                return False
    except Exception as e:
        print(f"❌ Ошибка проверки Chrome: {e}")
        return False
    print("✅ Chrome установлен")
    print()


def check_chromedriver():
    """Проверить ChromeDriver"""
    print("=== ПРОВЕРКА CHROMEDRIVER ===")
    try:
        from webdriver_manager.chrome import ChromeDriverManager
        from selenium.webdriver.chrome.service import Service

        # Пробуем получить путь к ChromeDriver
        driver_path = ChromeDriverManager().install()
        print(f"ChromeDriver путь: {driver_path}")
        print("✅ ChromeDriver настроен")
    except Exception as e:
        print(f"❌ Ошибка ChromeDriver: {e}")
        print("Пробуем альтернативный метод...")

        try:
            # Пробуем найти в PATH
            result = subprocess.run(["chromedriver", "--version"], capture_output=True, text=True)
            if result.returncode == 0:
                print(f"ChromeDriver в PATH: {result.stdout.strip()}")
            else:
                print("❌ ChromeDriver не найден в PATH")
                return False
        except Exception as e2:
            print(f"❌ Альтернативный метод также не сработал: {e2}")
            return False
    print()


def test_simple_browser():
    """Простой тест браузера"""
    print("=== ТЕСТ БРАУЗЕРА ===")
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options

        options = Options()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--disable-gpu")

        print("Запускаем тестовый браузер...")
        driver = webdriver.Chrome(options=options)
        driver.get("https://www.google.com")
        print(f"Title: {driver.title}")
        driver.quit()
        print("✅ Тест браузера пройден успешно!")
        return True
    except Exception as e:
        print(f"❌ Тест браузера провален: {e}")
        return False
    print()


def main():
    """Основная функция диагностики"""
    print("🚀 ДИАГНОСТИКА ОКРУЖЕНИЯ ДЛЯ АВТОТЕСТОВ")
    print("=" * 50)

    checks = [
        check_python,
        check_selenium,
        check_chrome,
        check_chromedriver,
        test_simple_browser
    ]

    results = []
    for check in checks:
        try:
            result = check()
            results.append(result if result is not None else True)
        except Exception as e:
            print(f"❌ Ошибка в проверке {check.__name__}: {e}")
            results.append(False)

    print("=" * 50)
    print("📊 РЕЗУЛЬТАТЫ ДИАГНОСТИКИ:")

    if all(results):
        print("✅ Все проверки пройдены! Окружение готово к работе.")
        print("\n🎯 Рекомендации:")
        print("1. Запустите тесты: python run_tests.py --test-type smoke")
        print("2. Для отладки: python run_tests.py --with-browser")
    else:
        print("❌ Некоторые проверки не пройдены.")
        print("\n🔧 Рекомендации по устранению проблем:")
        print("1. Убедитесь, что установлен Chrome браузер")
        print("2. Установите ChromeDriver: https://chromedriver.chromium.org/")
        print("3. Добавьте ChromeDriver в PATH или положите в папку drivers/")
        print("4. Переустановите зависимости: pip install -r requirements.txt")

        # Специфичные рекомендации для Windows
        if platform.system() == "Windows":
            print("\n💡 Для Windows:")
            print("• Скачайте ChromeDriver с https://chromedriver.chromium.org/")
            print("• Распакуйте chromedriver.exe в папку C:\\Windows\\System32\\")
            print("• Или создайте папку drivers/ в проекте и положите туда")


if __name__ == "__main__":
    main()