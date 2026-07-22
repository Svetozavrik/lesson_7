from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def open(self):
        self.driver.get("https://www.saucedemo.com/")
        return self
    
    def login(self, username, password):
        self.wait.until(EC.element_to_be_clickable((By.ID, "user-name"))).send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()
       
        self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "inventory_item")))

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def add_products_to_cart(self, products_list):
        for product in products_list:
            add_button = self.wait.until(
                EC.element_to_be_clickable(
                    (By.XPATH, f"//div[text()='{product}']/ancestor::div[@class='inventory_item']//button")
                )
            )
            add_button.click()
    
    def go_to_cart(self):
        self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link"))).click()
      
        self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "cart_list")))

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
    
    def get_cart_items_count(self):
        items = self.driver.find_elements(By.CLASS_NAME, "cart_item")
        return len(items)
    
    def proceed_to_checkout(self):
        self.wait.until(EC.element_to_be_clickable((By.ID, "checkout"))).click()
      
        self.wait.until(EC.presence_of_element_located((By.ID, "first-name")))

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)
    
    def fill_checkout_form(self, first_name, last_name, postal_code):
        self.wait.until(EC.element_to_be_clickable((By.ID, "first-name"))).send_keys(first_name)
        self.driver.find_element(By.ID, "last-name").send_keys(last_name)
        self.driver.find_element(By.ID, "postal-code").send_keys(postal_code)
        self.driver.find_element(By.ID, "continue").click()
      
        self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "summary_total_label")))
    
    def get_total_amount(self):
        total_text = self.driver.find_element(By.CLASS_NAME, "summary_total_label").text
        return float(total_text.replace("Total: $", ""))
    
        