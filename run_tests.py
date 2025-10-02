#!/usr/bin/env python3
"""
Упрощенный скрипт запуска тестов для отладки
"""

import os
import sys
import subprocess
import argparse


def setup_environment():
    """Базовая настройка окружения"""
    os.makedirs("reports/screenshots", exist_ok=True)
    os.makedirs("reports/allure-results", exist_ok=True)
    os.makedirs("logs", exist_ok=True)


def run_smoke_tests(headless=True):
    """Запуск smoke тестов"""
    print("🚀 Запуск smoke тестов...")

    base_cmd = [
        sys.executable, "-m", "pytest",
        "tests/test_form_fields_positive.py::TestFormFieldsPositive::test_complete_form_submission",
        "-v",
        "--tb=short",
        "--alluredir=reports/allure-results"
    ]

    if headless:
        os.environ["HEADLESS"] = "true"
    else:
        if "HEADLESS" in os.environ:
            del os.environ["HEADLESS"]

    try:
        result = subprocess.run(base_cmd, check=False)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Ошибка запуска тестов: {e}")
        return False


def run_environment_check():
    """Запуск проверки окружения"""
    print("🔍 Проверка окружения...")
    try:
        result = subprocess.run([sys.executable, "check_environment.py"], check=False)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Ошибка проверки окружения: {e}")
        return False


def main():
    parser = argparse.ArgumentParser(description="Запуск UI тестов")
    parser.add_argument("--check", action="store_true", help="Только проверить окружение")
    parser.add_argument("--smoke", action="store_true", help="Запустить smoke тесты")
    parser.add_argument("--with-browser", action="store_true", help="Запустить с видимым браузером")
    parser.add_argument("--all", action="store_true", help="Запустить все тесты")

    args = parser.parse_args()

    setup_environment()

    if args.check:
        # Только проверка окружения
        success = run_environment_check()
        sys.exit(0 if success else 1)

    if args.smoke:
        # Smoke тесты
        success = run_smoke_tests(headless=not args.with_browser)
        sys.exit(0 if success else 1)

    if args.all:
        # Все тесты
        print("🚀 Запуск всех тестов...")
        cmd = [
            sys.executable, "-m", "pytest",
            "tests/",
            "-v",
            "--alluredir=reports/allure-results"
        ]

        if not args.with_browser:
            os.environ["HEADLESS"] = "true"
        else:
            if "HEADLESS" in os.environ:
                del os.environ["HEADLESS"]

        try:
            result = subprocess.run(cmd, check=False)
            sys.exit(result.returncode)
        except Exception as e:
            print(f"❌ Ошибка запуска тестов: {e}")
            sys.exit(1)

    print("🔍 Проверка окружения...")
    success = run_environment_check()

    if success:
        print("\n✅ Окружение настроено правильно!")
        print("\n📝 Доступные команды:")
        print("  python run_tests.py --check     - только проверка окружения")
        print("  python run_tests.py --smoke     - запуск smoke тестов")
        print("  python run_tests.py --all       - запуск всех тестов")
        print("  python run_tests.py --with-browser - запуск с видимым браузером")
        print("\nПример: python run_tests.py --smoke --with-browser")
    else:
        print("\n❌ Есть проблемы с окружением")
        print("Убедитесь, что все зависимости установлены и Chrome доступен")
        sys.exit(1)


if __name__ == "__main__":
    main()