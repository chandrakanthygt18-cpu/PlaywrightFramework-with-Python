import pytest
from playwright.sync_api import Page,expect

@pytest.fixture(scope="session")
def base_url():
    return "https://testautomationpractice.blogspot.com/"


def test_radio_buttons(page:Page, base_url):
    page.goto(base_url)
    male_radio=page.locator("#male")

    #visibility of element and enabled
    expect(male_radio).to_be_visible()
    expect(male_radio).to_be_enabled()

    #Male Radio button should not be checked(default)
    expect(male_radio).not_to_be_checked()

    #select /check radio button--action
    male_radio.check()
    #Male button should be checked
    expect(male_radio).to_be_checked()
    page.wait_for_timeout(5000)

    # Femal Radio button
    female_radio_button=page.locator("#female")
    expect(female_radio_button).to_be_visible()
    expect(female_radio_button).to_be_enabled()
    #female radio  button should not be checked
    expect(female_radio_button).not_to_be_checked()
    # Female button should be checked
    female_radio_button.check()
    #female has to be checked
    expect(female_radio_button).to_be_checked()




