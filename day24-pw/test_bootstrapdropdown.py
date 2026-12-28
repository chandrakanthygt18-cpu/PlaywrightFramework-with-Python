import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def base_url():
    return "https://opensource-demo.orangehrmlive.com/web/index.php/auth/login"

def test_bootstrapdropdown(page:Page,base_url):
    page.goto(base_url)

    page.locator("input[name='username']").fill("Admin")
    page.locator("input[name='password']").fill("admin123")
    page.locator("button[type='submit']").click()
    page.wait_for_timeout(1000)

    #click on PIM
    page.get_by_text("PIM").click()
    page.wait_for_timeout(1000)

    #click on the job titleDropdown
    page.locator("form i").nth(2).click()#this will open the actions
    page.wait_for_timeout(1000)


    # another example of bootstrap here
    page.goto("https://www.w3schools.com/bootstrap5/bootstrap_dropdowns.php?utm_source=chatgpt.com")
    #page.locator("button[class='btn btn-primary dropdown-toggle']").nth(0).click()
    page.wait_for_timeout(1000)
    page.locator("button[class='btn btn-primary dropdown-toggle']").nth(-1).click()
    page.locator("button[class='btn btn-primary dropdown-toggle']").select_option("")
    page.wait_for_timeout(10000)




