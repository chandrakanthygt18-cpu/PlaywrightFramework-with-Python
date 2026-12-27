import pytest
from selenium.webdriver.chrome import webdriver
from selenium.webdriver.common.by import By


class TestLogin:
    def test_login_chrome(self):
        from selenium.webdriver.chrome.service import Service
        self.serv_Obj=Service('C:\Drivers 1\chromedriver-win64\chromedriver-win64\chromedriver.exe')
        self.driver=webdriver.Chrome(service=self.serv_Obj)
        self.driver.get('https://opensource-demo.orangehrmlive.com/web/index.php/auth/login')
        self.driver.find_element(By.ID,'username').send_keys('') 
    def test_login_edge(self):
        pass
    def test_login_firefox(self):
        pass

