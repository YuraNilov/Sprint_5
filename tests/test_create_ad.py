from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import (LoginModalLocators, CreateAdPageLocators, ProfilePageLocators, MainPageLocators, AuthModalLocators)
from data import BASE_URL, PROFILE_ENDPOINT, EXISTING_USER_EMAIL, EXISTING_USER_PASSWORD, AD_DESCRIPTION, AD_PRICE
from helpers import generate_random_ad_title


class TestCreateAdvertisement:
    """Тесты функциональности создания объявлений"""

    def test_create_ad_unauthenticated_user(self, driver):
        """Тест создания объявления неавторизованным пользователем"""
        wait = WebDriverWait(driver, 10)
        driver.get(BASE_URL)
        
        # Пытаемся создать объявление без авторизации
        wait.until(EC.element_to_be_clickable(MainPageLocators.CREATE_AD_BUTTON)).click()
        
        # Проверяем, что открылось модальное окно авторизации
        email_input = wait.until(EC.visibility_of_element_located(AuthModalLocators.EMAIL_INPUT))
        
        assert email_input.is_displayed(), "Модальное окно авторизации не отображается"

    def test_create_ad_authenticated_user(self, driver):
        """Тест создания объявления авторизованным пользователем"""
        wait = WebDriverWait(driver, 10)
        driver.get(BASE_URL)
        
        # Логинимся
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(LoginModalLocators.EMAIL_INPUT)).send_keys(EXISTING_USER_EMAIL)
        driver.find_element(*LoginModalLocators.PASSWORD_INPUT).send_keys(EXISTING_USER_PASSWORD)
        driver.find_element(*LoginModalLocators.LOGIN_BUTTON).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_AVATAR))
        
        # Создаём объявление
        wait.until(EC.element_to_be_clickable(MainPageLocators.CREATE_AD_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(CreateAdPageLocators.NAME_INPUT))
        
        # Заполняем форму
        ad_title = generate_random_ad_title()
        driver.find_element(*CreateAdPageLocators.NAME_INPUT).send_keys(ad_title)
        driver.find_element(*CreateAdPageLocators.DESCRIPTION_TEXTAREA).send_keys(AD_DESCRIPTION)
        driver.find_element(*CreateAdPageLocators.PRICE_INPUT).send_keys(AD_PRICE)
        
        # Выбираем категорию
        driver.find_element(*CreateAdPageLocators.CATEGORY_DROPDOWN_BUTTON).click()
        wait.until(EC.element_to_be_clickable(CreateAdPageLocators.CATEGORY_OPTION_BOOKS)).click()
        
        # Выбираем город
        driver.find_element(*CreateAdPageLocators.CITY_DROPDOWN_BUTTON).click()
        wait.until(EC.element_to_be_clickable(CreateAdPageLocators.CITY_OPTION_KAZAN)).click()
        
        # Выбираем состояние товара
        driver.execute_script("arguments[0].click();", driver.find_element(*CreateAdPageLocators.CONDITION_USED))
        
        # Публикуем объявление
        driver.find_element(*CreateAdPageLocators.PUBLISH_BUTTON).click()
        
        # Ждём завершения публикации
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_AVATAR))
        
        # Переходим в профиль
        driver.get(BASE_URL + PROFILE_ENDPOINT)
        wait.until(EC.presence_of_element_located(ProfilePageLocators.AD_CARDS))
        
        # Переходим на последнюю страницу профиля
        previous_titles = []
        
        while True:
            # Получаем текущие названия
            current_titles = driver.find_elements(*ProfilePageLocators.AD_TITLE)
            current_titles_text = [title.text for title in current_titles]
            
            # Проверяем, можно ли перейти дальше
            next_buttons = driver.find_elements(*ProfilePageLocators.NEXT_PAGE_BUTTON)
            
            # Если кнопки нет или она disabled - последняя страница
            if not next_buttons or 'disabled' in next_buttons[0].get_attribute('class'):
                ad_titles_text = current_titles_text
                break
            
            # Если контент не меняется - последняя страница
            if current_titles_text == previous_titles:
                ad_titles_text = current_titles_text
                break
            
            # Сохраняем текущие названия для сравнения
            previous_titles = current_titles_text
            
            # Кликаем на кнопку "вперёд"
            try:
                current_button = next_buttons[0]
                current_button.click()
                
                # Ждём обновления контента
                wait.until(EC.staleness_of(current_titles[0] if current_titles else current_button))
                wait.until(EC.presence_of_element_located(ProfilePageLocators.AD_CARDS))
                
            except Exception:
                ad_titles_text = current_titles_text
                break
        
        assert ad_title in ad_titles_text, f"Объявление с названием '{ad_title}' не найдено в профиле. Найдены: {ad_titles_text}"