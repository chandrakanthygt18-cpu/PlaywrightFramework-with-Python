
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.maximize_window()

driver.get("https://opensource-demo.orangehrmlive.com/")

print("Application Title:", driver.title)

wait = WebDriverWait(driver, 15)

# Enter Username
username = wait.until(
    EC.visibility_of_element_located((By.NAME, "username"))
)
username.send_keys("Admin")

# Enter Password
password = driver.find_element(By.NAME, "password")
password.send_keys("admin123")

# Click Login Button
login_button = driver.find_element(
    By.CSS_SELECTOR, "button[type='submit']"
)
login_button.click()

# Wait for Dashboard
wait.until(
    EC.url_contains("dashboard")
)

act_title = driver.title
exp_title = "OrangeHRM"

if act_title == exp_title:
    print("Login Test Passed")
else:
    print("Login Test Failed")

driver.quit()
