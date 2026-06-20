from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_loginpage(driver):



    driver.get("https://theracareweb.online/landing.php")
    driver.maximize_window()

    get_started = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.XPATH, "//button[@id='get-started-btn']")
        )
    )
    get_started.click()

    username = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.XPATH, "//input[@id='username']")
        )
    )

    username.send_keys("2023-004")

    password = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.XPATH, "//input[@id='password']")
        )
    )

    password.send_keys("Test@1234")

    login_button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.XPATH, "//button[normalize-space()='Login']")
        )
    )

    login_button.click()

    our_services = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.XPATH, "//h2[normalize-space()='Our Services']")
        )
    )

    assert our_services.is_displayed()