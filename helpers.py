import random
import string


def generate_random_email():
    """Генерация случайного email для регистрации"""
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"test_{random_string}@test.ru"


def generate_random_ad_title():
    """Генерация уникального названия объявления"""
    length = random.randint(5, 25)
    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    return f"Книга {random_string}"