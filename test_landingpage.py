from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_landingpage(driver):
    driver.get("https://theracareweb.online/landing.php")
    header = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.XPATH, "//div[contains(@class,'text-blue-900')]")
        )
    )

    assert header.is_displayed()