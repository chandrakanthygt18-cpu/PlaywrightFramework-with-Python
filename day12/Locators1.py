from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service_obj=Service(r"C:\Drivers 1\chromedriver-win64\chromedriver-win64\chromedriver.exe")

driver=webdriver.Chrome(service=service_obj)

driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

driver.find_element(By.ID,"small-searchterms").send_keys("Asus Laptop")