from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, LoginModalLocators, RegistrationModalLocators
from data import BASE_URL, TEST_PASSWORD, INVALID_EMAIL, EXISTING_USER_EMAIL, EXISTING_USER_PASSWORD
from helpers import generate_random_email


class TestRegistration:
    """Тесты функциональности регистрации пользователя"""
    
    def test_successful_registration(self, driver):
        """Тест успешной регистрации нового пользователя"""
        wait = WebDriverWait(driver, 10)
        driver.get(BASE_URL)
        
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(LoginModalLocators.NO_ACCOUNT_BUTTON)).click()
        
        email = generate_random_email()
        wait.until(EC.visibility_of_element_located(RegistrationModalLocators.EMAIL_INPUT)).send_keys(email)
        driver.find_element(*RegistrationModalLocators.PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*RegistrationModalLocators.CONFIRM_PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*RegistrationModalLocators.CREATE_ACCOUNT_BUTTON).click()
        
        user_avatar = wait.until(EC.visibility_of_element_located(MainPageLocators.USER_AVATAR))
        assert user_avatar.is_displayed(), "Аватар пользователя не отображается после регистрации"

    def test_registration_invalid_email(self, driver):
        """Тест регистрации с email не по маске"""
        wait = WebDriverWait(driver, 10)
        driver.get(BASE_URL)
        
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(LoginModalLocators.NO_ACCOUNT_BUTTON)).click()
        
        # Заполняем все поля формы
        wait.until(EC.visibility_of_element_located(RegistrationModalLocators.EMAIL_INPUT)).send_keys(INVALID_EMAIL)
        driver.find_element(*RegistrationModalLocators.PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*RegistrationModalLocators.CONFIRM_PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*RegistrationModalLocators.CREATE_ACCOUNT_BUTTON).click()
        
        # Ждём появления ошибки и проверяем все требования
        wait.until(EC.visibility_of_element_located(RegistrationModalLocators.ERROR_MESSAGE))
        
        # Находим элементы заново после клика (избегаем StaleElement)
        error_email = driver.find_element(*RegistrationModalLocators.ERROR_EMAIL_FIELD)
        error_password = driver.find_element(*RegistrationModalLocators.ERROR_PASSWORD_FIELD)
        error_confirm = driver.find_element(*RegistrationModalLocators.ERROR_CONFIRM_PASSWORD_FIELD)
        error_message = driver.find_element(*RegistrationModalLocators.ERROR_MESSAGE)
        
        assert all([
            error_email.is_displayed(),
            error_password.is_displayed(), 
            error_confirm.is_displayed(),
            error_message.text == "Ошибка"
        ]), "Не все поля выделены красным или неверное сообщение об ошибке"

    def test_registration_existing_user(self, driver):
        """Тест регистрации уже существующего пользователя"""
        wait = WebDriverWait(driver, 10)
        driver.get(BASE_URL)
        
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(LoginModalLocators.NO_ACCOUNT_BUTTON)).click()
        
        wait.until(EC.visibility_of_element_located(RegistrationModalLocators.EMAIL_INPUT)).send_keys(EXISTING_USER_EMAIL)
        driver.find_element(*RegistrationModalLocators.PASSWORD_INPUT).send_keys(EXISTING_USER_PASSWORD)
        driver.find_element(*RegistrationModalLocators.CONFIRM_PASSWORD_INPUT).send_keys(EXISTING_USER_PASSWORD)
        driver.find_element(*RegistrationModalLocators.CREATE_ACCOUNT_BUTTON).click()
        
        # Ждём появления сообщения об ошибке и проверяем
        error_message = wait.until(EC.visibility_of_element_located(RegistrationModalLocators.ERROR_MESSAGE))
        
        assert error_message.text == "Ошибка", "Сообщение об ошибке не отображается для существующего пользователя"