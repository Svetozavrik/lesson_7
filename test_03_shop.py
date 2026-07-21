import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from lesson_7.shop_page import LoginPage, InventoryPage, CartPage, CheckoutPage

@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    driver.implicitly_wait(5)
    yield driver
    driver.quit()

def test_shop_checkout(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    
    inventory_page = InventoryPage(driver)
    products = ["Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt", "Sauce Labs Onesie"]
    inventory_page.add_products_to_cart(products)
    
    inventory_page.go_to_cart()
    
    cart_page = CartPage(driver)
    assert cart_page.get_cart_items_count() == 3
    
    cart_page.proceed_to_checkout()
    
    checkout_page = CheckoutPage(driver)
    checkout_page.fill_checkout_form("Светлана", "Баженова", "123456")
    
    total_value = checkout_page.get_total_amount()
    assert round(total_value, 2) == 58.29
    
  
