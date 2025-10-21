from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import LoginModalLocators, MainPageLocators, ProfilePageLocators
from data import BASE_URL, EXISTING_USER_EMAIL, EXISTING_USER_PASSWORD


class TestLogout:
    """Тесты функциональности выхода пользователя"""
    
    def test_successful_logout(self, driver):
        """Тест успешного выхода пользователя"""
        wait = WebDriverWait(driver, 10)
        driver.get(BASE_URL)
        
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(LoginModalLocators.EMAIL_INPUT)).send_keys(EXISTING_USER_EMAIL)
        driver.find_element(*LoginModalLocators.PASSWORD_INPUT).send_keys(EXISTING_USER_PASSWORD)
        driver.find_element(*LoginModalLocators.LOGIN_BUTTON).click()
        wait.until(EC.visibility_of_element_located(MainPageLocators.USER_AVATAR))
        
        # Кликаем на аватар для перехода в профиль
        driver.find_element(*MainPageLocators.USER_AVATAR).click()
        driver.find_element(*ProfilePageLocators.LOGOUT_BUTTON).click()
        
        login_button = wait.until(EC.visibility_of_element_located(MainPageLocators.LOGIN_REGISTER_BUTTON))
        assert login_button.is_displayed(), "Кнопка входа не отображается после выхода"