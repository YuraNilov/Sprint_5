from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import LoginModalLocators, MainPageLocators
from data import BASE_URL, EXISTING_USER_EMAIL, EXISTING_USER_PASSWORD


class TestLogin:
    """Тесты функциональности входа пользователя"""
    
    def test_successful_login(self, driver):
        """Тест успешного входа пользователя"""
        wait = WebDriverWait(driver, 10)
        driver.get(BASE_URL)
        
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.visibility_of_element_located(LoginModalLocators.EMAIL_INPUT)).send_keys(EXISTING_USER_EMAIL)
        driver.find_element(*LoginModalLocators.PASSWORD_INPUT).send_keys(EXISTING_USER_PASSWORD)
        driver.find_element(*LoginModalLocators.LOGIN_BUTTON).click()
        
        user_avatar = wait.until(EC.visibility_of_element_located(MainPageLocators.USER_AVATAR))
        assert user_avatar.is_displayed(), "Аватар пользователя не отображается после входа"