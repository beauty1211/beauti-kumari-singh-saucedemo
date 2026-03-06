import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver=webdriver.Chrome()
driver.get("https://www.saucedemo.com")
driver.maximize_window()
time.sleep(5)
driver.find_element(By.ID , "user-name").send_keys("standard_user")
time.sleep(2)
driver.find_element(By.ID, "password").send_keys("secret_sauce")
time.sleep(2)
driver.find_element(By.ID, "login-button").click()
time.sleep(3)


#validation

title = driver.find_element(By.CLASS_NAME, "title").text

if title == "Products":
    print("User should land on Products page")
else:
    print("User not on Products page")

#dropdown sorting
dropdown = driver.find_element(By.CLASS_NAME, "product_sort_container")
select = Select(dropdown)
select.select_by_visible_text("Price (low to high)")
time.sleep(3)

#add to cart
driver.find_element(By.ID, "add-to-cart-sauce-labs-bike-light").click()
time.sleep(2)

driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()
time.sleep(2)

# open cart
driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
time.sleep(3)


cart_items = driver.find_elements(By.CLASS_NAME, "cart_item")
if len(cart_items) == 2:
    print("Task 3 Pass")
else:
    print("Task 3 Fail")

# checkout
driver.find_element(By.ID, "checkout").click()
time.sleep(2)

driver.find_element(By.ID,"first-name").send_keys("Test")
time.sleep(2)
driver.find_element(By.ID,"last-name").send_keys("User")
time.sleep(2)
driver.find_element(By.ID,"postal-code").send_keys("560001")
time.sleep(2)
driver.find_element(By.ID,"continue").click()
time.sleep(2)
driver.find_element(By.ID,"finish").click()
time.sleep(2)

complete_text = driver.find_element(By.CLASS_NAME, "complete-header").text
if complete_text == "THANK YOU FOR YOUR ORDER":
    print("Task 4 Pass")
else:
    print("Task 4 Fail")



driver.find_element(By.ID,"react-burger-menu-btn").click()
time.sleep(2)
driver.find_element(By.ID,"logout_sidebar_link").click()
time.sleep(2)

# Verify login page
if driver.find_element(By.ID, "login-button").is_displayed():
    print("Task 5 Pass")
else:
    print("Task 5 Fail")

driver.quit()


