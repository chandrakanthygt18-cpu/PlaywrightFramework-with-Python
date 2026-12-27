import time
import re

from playwright.sync_api import Page,expect


# 1) page.get_by_alt_text()
# 2) page.get_by_text()
# 3) page.get_by_role()
# 4) page.get_by_label
# 5) page.get_by_placeholder()
# 6) page.get_by_title()
# 7)page.get_by_test_id()


def test_verify_pwlocators(page:Page):
    page.goto("https://rahulshettyacademy.com/seleniumPractise/?utm_source=chatgpt.com#/")
    #time.sleep(5)
    page.wait_for_timeout(5000)

    #page.goto("https://rahulshettyacademy.com/seleniumPractise/?utm_source=chatgpt.com#/offers")
    #page.wait_for_timeout(5000)




    logo=page.get_by_alt_text("Beans - 1 Kg")
    expect(logo).to_be_visible()

    # 2) get_by_text()
    expect(page.get_by_text("Beans - 1 Kg")).to_be_visible() #full text
    expect(page.get_by_text("Beans")).to_be_visible()
    expect(page.get_by_text(re.compile(".*Beans.*"))).to_be_visible()

    # 3)get_by_role()
    expect(page.get_by_role("heading",name="Capsicum")).to_be_visible()

    page.goto("https://testqualityhub.com/practice/register/?utm_source=chatgpt.com")
    page.wait_for_timeout(5000)

    # 4)page.get_by_label

    page.get_by_label("Full name").fill("Devika Nair")
    # page.get_by_text("Email").fill("devikanair@gmail.com")
    # page.get_by_label("Password").fill("Nayana@chandan1")
    # page.get_by_label("Confirm password").fill("Nayana@chandan1")
    # page.wait_for_timeout(50000)

    # 5)page.get_by_placeholder()
    page.goto("https://demoqa.com/automation-practice-form?utm_source=chatgpt.com")
    page.wait_for_timeout(5000)

    page.get_by_placeholder("First Name").fill("Nayana")

    # 6) page.get_by_title()

    page.goto("https://www.w3schools.com/")
    expect(page.get_by_title("I'm a tooltip")).to_have_text("tooltip")
    expect(page.get_by_title("I'm a header")).to_have_text("header")
    page.wait_for_timeout(5000)

    # 7) page.get_by_test_id()
    expect(page.get_by_test_id("profile-name")).to_have_text("Nayana")
    expect(page.get_by_test_id("profile-email")).to_have_text("nayanasharma@gmail.com")







