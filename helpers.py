import random
import string
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
from selenium.webdriver.common.by import By
from locators import ProfilePageLocators
from data import PROFILE_URL


def generate_random_email():
    """Генерация случайного email для регистрации"""
    random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"test_{random_string}@test.ru"


def generate_random_ad_title():
    """Генерация уникального названия объявления"""
    length = random.randint(5, 25)
    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    return f"Книга {random_string}"


def get_all_ad_titles_from_last_page(driver, wait):
    """Получает все названия объявлений с последней страницы профиля"""
    driver.get(PROFILE_URL)
    wait.until(EC.presence_of_element_located(ProfilePageLocators.AD_CARDS))
    
    # Переходим на последнюю страницу
    previous_titles = []
    
    while True:
        # Получаем текущие названия
        current_titles = driver.find_elements(*ProfilePageLocators.AD_TITLE)
        current_titles_text = [title.text for title in current_titles]
        
        # Проверяем, можно ли перейти дальше
        next_buttons = driver.find_elements(*ProfilePageLocators.NEXT_PAGE_BUTTON)
        
        # Если кнопки нет или она disabled - последняя страница
        if not next_buttons or 'disabled' in next_buttons[0].get_attribute('class'):
            return current_titles_text
        
        # Если контент не меняется - последняя страница
        if current_titles_text == previous_titles:
            return current_titles_text
        
        # Сохраняем текущие названия для сравнения
        previous_titles = current_titles_text
        
        # Кликаем на кнопку "вперёд"
        try:
            current_button = next_buttons[0]
            current_button.click()
            
            # Ждём обновления контента
            wait.until(EC.staleness_of(current_titles[0] if current_titles else current_button))
            wait.until(EC.presence_of_element_located(ProfilePageLocators.AD_CARDS))
            
        except (TimeoutException, StaleElementReferenceException):
            return current_titles_text