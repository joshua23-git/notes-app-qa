"""
Selenium login-flow tests against a public practice site.

Site:        https://the-internet.herokuapp.com/login
Valid login: username "tomsmith" / password "SuperSecretPassword!"
             (credentials are published on the practice page itself)

Run:
    pip install -r requirements.txt
    pytest test_login.py -v
Add --headless-run by setting HEADLESS=1 in the environment:
    HEADLESS=1 pytest test_login.py -v
"""
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

BASE_URL = "https://the-internet.herokuapp.com"
LOGIN_URL = f"{BASE_URL}/login"
VALID_USER = "tomsmith"
VALID_PASS = "SuperSecretPassword!"


@pytest.fixture
def driver():
    options = Options()
    if os.environ.get("HEADLESS") == "1":
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,800")
    drv = webdriver.Chrome(options=options)  # Selenium Manager finds the driver
    drv.implicitly_wait(0)  # use explicit waits only
    yield drv
    drv.quit()


def login(driver, username, password):
    driver.get(LOGIN_URL)
    wait = WebDriverWait(driver, 10)
    wait.until(EC.visibility_of_element_located((By.ID, "username")))
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


def flash_text(driver):
    flash = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "flash"))
    )
    return flash.text


def test_valid_login_and_logout(driver):
    login(driver, VALID_USER, VALID_PASS)

    # Wait for the redirect: reading the URL right after the click can run
    # before the browser has navigated to the secure page.
    WebDriverWait(driver, 10).until(EC.url_contains("/secure"))
    assert "/secure" in driver.current_url
    assert "You logged into a secure area!" in flash_text(driver)

    driver.find_element(By.CSS_SELECTOR, "a.button[href='/logout']").click()

    WebDriverWait(driver, 10).until(EC.url_contains("/login"))
    assert "You logged out of the secure area!" in flash_text(driver)


def test_invalid_password_shows_error(driver):
    login(driver, VALID_USER, "wrong-password")

    assert "/login" in driver.current_url
    assert "Your password is invalid!" in flash_text(driver)


def test_invalid_username_shows_error(driver):
    login(driver, "nobody", VALID_PASS)

    assert "/login" in driver.current_url
    assert "Your username is invalid!" in flash_text(driver)


def test_empty_credentials_show_error(driver):
    login(driver, "", "")

    assert "/login" in driver.current_url
    assert "Your username is invalid!" in flash_text(driver)
