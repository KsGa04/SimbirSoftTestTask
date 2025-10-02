from faker import Faker

fake = Faker()


class FormTestData:
    # Валидные данные
    VALID_NAMES = [
        "John Doe",
        "Анна Иванова",
        "Test User",
        "User123",
        "A" * 50  # Граничное значение
    ]

    VALID_PASSWORDS = [
        "password123",
        "SecurePass!",
        "12345678",
        "A" * 20  # Граничное значение
    ]

    VALID_EMAILS = [
        "test@example.com",
        "user.name@domain.co.uk",
        "test+tag@example.org"
    ]

    # Невалидные данные
    INVALID_NAMES = [
        "",  # Пустое поле
        "   ",  # Только пробелы
        "A" * 51  # Превышение максимальной длины
    ]

    INVALID_PASSWORDS = [
        "",  # Пустое поле
        "   ",  # Только пробелы
        "short",  # Слишком короткий
        "A" * 21  # Превышение максимальной длины
    ]

    INVALID_EMAILS = [
        "",  # Пустое поле
        "invalid-email",
        "user@",
        "@domain.com",
        "user@domain",
        "user@.com",
        "user@domain.",
        " user@domain.com ",  # Пробелы
    ]

    # Комбинации напитков
    DRINK_COMBINATIONS = [
        ["Milk"],
        ["Coffee"],
        ["Milk", "Coffee"],
        ["Tea"],
        ["Water"],
        ["Milk", "Tea"],
        ["Coffee", "Water"],
        []  # Ничего не выбрано
    ]

    # Цвета
    COLORS = ["Yellow", "Red", "Blue", "Green"]

    @classmethod
    def generate_valid_email(cls):
        return fake.email()

    @classmethod
    def generate_valid_name(cls):
        return fake.name()

    @classmethod
    def generate_valid_password(cls):
        return fake.password(length=12)