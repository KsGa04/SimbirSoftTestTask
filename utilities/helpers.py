import random
import string
import re
from typing import List

def generate_random_string(length: int = 8) -> str:
    """Сгенерировать случайную строку"""
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

def generate_email(domain: str = "example.com") -> str:
    """Сгенерировать валидный email"""
    return f"test_{generate_random_string(6)}@{domain}"

def generate_invalid_emails() -> List[str]:
    """Генератор некорректных email адресов"""
    return [
        "invalid-email",
        "missing@domain",
        "@nodomain.com",
        "spaces in@email.com",
        "double@@email.com",
        "toolong" + "a"*100 + "@example.com",
        "special!chars@example.com",
        "..dots@example.com"
    ]

def generate_xss_payloads() -> List[str]:
    """Генератор XSS payloads для тестирования"""
    return [
        "<script>alert('XSS')</script>",
        "<img src=x onerror=alert('XSS')>",
        "<svg onload=alert('XSS')>",
        "javascript:alert('XSS')",
        "<body onload=alert('XSS')>"
    ]

def generate_sql_injection_payloads() -> List[str]:
    """Генератор SQL injection payloads"""
    return [
        "' OR '1'='1",
        "'; DROP TABLE users; --",
        "' UNION SELECT * FROM passwords--",
        "' AND 1=1--",
        "' OR 1=1--"
    ]

def generate_boundary_values(field_type: str) -> List[str]:
    """Генератор граничных значений для разных типов полей"""
    if field_type == "name":
        return [
            "A",  # Минимальная длина
            "A" * 255,  # Максимальная разумная длина
            "John Doe Jr.",  # С пробелами
            "María José",  # Специальные символы
            "123456",  # Только цифры
        ]
    elif field_type == "password":
        return [
            "1",  # Минимальная длина
            "P" * 128,  # Длинный пароль
            "Pass123!",  # Со спецсимволами
            "паролькириллицей",  # Кириллица
        ]
    return []

def validate_email(email: str) -> bool:
    """Валидация email формата"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None