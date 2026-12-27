from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

# Set ChromeDriver path
service_obj = Service(
    r"C:\Drivers 1\chromedriver-win64\chromedriver-win64\chromedriver.exe"
)

# Launch Chrome browser
driver = webdriver.Chrome(service=service_obj)

# Open Facebook
driver.get("https://www.facebook.com/")

# Enter email or mobile number
#driver.find_element(By.CSS_SELECTOR, "input#m_login_email").send_keys("ABC")
driver.find_element(By.CSS_SELECTOR,"input.wbloks_1wbloks_67").send_keys("abc@gmail.com")