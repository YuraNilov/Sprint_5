from selenium.webdriver.common.by import By


class MainPageLocators:
    """Локаторы главной страницы"""
    LOGIN_REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Вход и регистрация')]")
    CREATE_AD_BUTTON = (By.XPATH, "//button[contains(text(), 'Разместить объявление')]")
    USER_AVATAR = (By.CSS_SELECTOR, "button.circleSmall")


class LoginModalLocators:
    """Локаторы модального окна входа"""
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")


class RegistrationModalLocators:
    """Локаторы модального окна регистрации"""
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    CONFIRM_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='submitPassword']")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")
    ERROR_EMAIL_FIELD = (By.CSS_SELECTOR, "div.input_inputError__fLUP9 input[name='email']")
    ERROR_PASSWORD_FIELD = (By.CSS_SELECTOR, "div.input_inputError__fLUP9 input[name='password']")
    ERROR_CONFIRM_PASSWORD_FIELD = (By.CSS_SELECTOR, "div.input_inputError__fLUP9 input[name='submitPassword']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "span.input_span__yWPqB")


class CreateAdPageLocators:
    """Локаторы страницы создания объявления"""
    NAME_INPUT = (By.CSS_SELECTOR, "input[name='name']")
    DESCRIPTION_TEXTAREA = (By.CSS_SELECTOR, "textarea[name='description']")
    PRICE_INPUT = (By.CSS_SELECTOR, "input[name='price']")
    CATEGORY_DROPDOWN_BUTTON = (By.CSS_SELECTOR, "input[name='category'] + button")
    CATEGORY_OPTION_BOOKS = (By.XPATH, "//button[contains(@class, 'dropDownMenu_btn__o8ARs')]//span[contains(text(), 'Книги')]")
    CITY_DROPDOWN_BUTTON = (By.CSS_SELECTOR, "input[name='city'] + button")
    CITY_OPTION_KAZAN = (By.XPATH, "//button[contains(@class, 'dropDownMenu_btn__o8ARs')]//span[contains(text(), 'Казань')]")
    CONDITION_USED = (By.CSS_SELECTOR, "input[value='Б/У']")
    PUBLISH_BUTTON = (By.XPATH, "//button[contains(text(), 'Опубликовать')]")


class ProfilePageLocators:
    """Локаторы страницы профиля"""
    MY_ADS_SECTION = (By.CSS_SELECTOR, "div.card")
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")
    AD_CARDS = (By.CSS_SELECTOR, "div.card")
    # Находит только первый h2 в блоке about (название)
    AD_TITLE = (By.CSS_SELECTOR, "div.about h2:first-child")
    # Кнопка следующей страницы
    NEXT_PAGE_BUTTON = (By.CSS_SELECTOR, "button.arrowButton--right")  


class AuthModalLocators:
    """Локаторы модального окна авторизации"""
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    MODAL_TITLE = (By.XPATH, "//*[contains(text(), 'авторизуйтесь')]")