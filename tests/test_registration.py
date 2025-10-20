from selenium.webdriver.support import expected_conditions as EC
from locators import MainPageLocators, LoginModalLocators, RegistrationModalLocators
from data import BASE_URL, TEST_PASSWORD, INVALID_EMAIL, EXISTING_USER_EMAIL, EXISTING_USER_PASSWORD
from helpers import generate_random_email


class TestRegistration:
    """Тесты функциональности регистрации пользователя"""
    
    def test_successful_registration(self, driver, wait):
        """Тест успешной регистрации нового пользователя"""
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

    def test_registration_invalid_email(self, driver, wait):
        """Тест регистрации с email не по маске"""
        driver.get(BASE_URL)
        
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(LoginModalLocators.NO_ACCOUNT_BUTTON)).click()
        
        # Заполняем ВСЕ поля формы (как требует сценарий)
        wait.until(EC.visibility_of_element_located(RegistrationModalLocators.EMAIL_INPUT)).send_keys(INVALID_EMAIL)
        driver.find_element(*RegistrationModalLocators.PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*RegistrationModalLocators.CONFIRM_PASSWORD_INPUT).send_keys(TEST_PASSWORD)
        driver.find_element(*RegistrationModalLocators.CREATE_ACCOUNT_BUTTON).click()
        
        # Проверяем ВСЕ требования: выделение полей красным + сообщение об ошибке
        error_email = wait.until(EC.visibility_of_element_located(RegistrationModalLocators.ERROR_EMAIL_FIELD))
        error_password = driver.find_element(*RegistrationModalLocators.ERROR_PASSWORD_FIELD)
        error_confirm = driver.find_element(*RegistrationModalLocators.ERROR_CONFIRM_PASSWORD_FIELD)
        error_message = driver.find_element(*RegistrationModalLocators.ERROR_MESSAGE)
        
        assert error_email.is_displayed(), "Поле Email не выделено красным"
        assert error_password.is_displayed(), "Поле Пароль не выделено красным"
        assert error_confirm.is_displayed(), "Поле Подтверждение пароля не выделено красным"
        assert error_message.text == "Ошибка", "Неверное сообщение об ошибке"

    def test_registration_existing_user(self, driver, wait):
        """Тест регистрации уже существующего пользователя"""
        driver.get(BASE_URL)
        
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_REGISTER_BUTTON)).click()
        wait.until(EC.element_to_be_clickable(LoginModalLocators.NO_ACCOUNT_BUTTON)).click()
        
        wait.until(EC.visibility_of_element_located(RegistrationModalLocators.EMAIL_INPUT)).send_keys(EXISTING_USER_EMAIL)
        driver.find_element(*RegistrationModalLocators.PASSWORD_INPUT).send_keys(EXISTING_USER_PASSWORD)
        driver.find_element(*RegistrationModalLocators.CONFIRM_PASSWORD_INPUT).send_keys(EXISTING_USER_PASSWORD)
        driver.find_element(*RegistrationModalLocators.CREATE_ACCOUNT_BUTTON).click()
        
        error_message = wait.until(EC.visibility_of_element_located(RegistrationModalLocators.ERROR_MESSAGE))
        assert error_message.text == "Ошибка", "Сообщение об ошибке не отображается для существующего пользователя"