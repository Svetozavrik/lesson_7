import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

class SlowCalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
    def set_delay(self, delay_value):
        delay_input = self.wait.until(EC.element_to_be_clickable((By.ID, "delay")))
        delay_input.clear()
        delay_input.send_keys(str(delay_value))
        self.delay = int(delay_value)

    def click_button(self, button_text):
        button = self.wait.until(EC.element_to_be_clickable((By.XPATH, f"//span[contains(text(), '{button_text}')]")))
        self.driver.execute_script("arguments[0].click();", button)

    def get_result(self):
        time.sleep(self.delay + 1)
        result = self.driver.find_element(By.CLASS_NAME, "screen").text
        return result

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_slow_calculator_addition(driver):
    driver.get("https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")
    
    calc = SlowCalculatorPage(driver)
    
    calc.set_delay(45)
    
    calc.click_button("7")
    calc.click_button("+")
    calc.click_button("8")
    calc.click_button("=")
    
    result = calc.get_result()
    
    assert result == "15"
   