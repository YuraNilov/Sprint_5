import pytest
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait


@pytest.fixture
def driver():
    """Фикстура для создания и закрытия драйвера."""
    driver = webdriver.Chrome() # Сработает, если chromedriver в PATH
    yield driver # Избавляет от необходимости вызывать driver.quit() в каждом тесте
    driver.quit()


@pytest.fixture
def wait(driver):
    """Фикстура для явных ожиданий"""
    return WebDriverWait(driver, timeout=10)