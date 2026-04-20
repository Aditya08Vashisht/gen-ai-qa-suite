import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import requests

@pytest.fixture(scope="session")
def chatbot_url():
    """Base URL for chatbot service"""
    return "http://localhost:8000"

@pytest.fixture(scope="session")
def api_base_url():
    """Base URL for API endpoints"""
    return "http://localhost:8000/api"

@pytest.fixture
def driver():
    """Selenium WebDriver fixture"""
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

@pytest.fixture
def api_session():
    """Requests session with default timeout"""
    session = requests.Session()
    session.timeout = 10
    yield session
    session.close()