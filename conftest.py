import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    """Фикстура для создания и закрытия драйвера."""
    driver = webdriver.Chrome() # Сработает, если chromedriver в PATH
    yield driver # Избавляет от необходимости вызывать driver.quit() в каждом тесте
    driver.quit()


@pytest.fixture
def wait(driver):
    """Фикстура для явных ожиданий"""
    from selenium.webdriver.support.ui import WebDriverWait
    return WebDriverWait(driver, timeout=10)