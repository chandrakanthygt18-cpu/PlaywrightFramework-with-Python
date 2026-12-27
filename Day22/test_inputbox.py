import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def base_url():
    return "https://testautomationpractice.blogspot.com/"


def test_inputbox(page: Page, base_url):

    page.goto(base_url)
    text_box=page.locator("#name")

    #scenario 1
    # Visibility of the element and enable or not
    expect(text_box).to_be_visible()
    expect(text_box).to_be_enabled()

    #check the attribute of the element
    expect(text_box).to_have_attribute("maxlength","15")

    # get an attribute of the element
    maxlength=text_box.get_attribute("maxlength")
    print("Maximum length of input box: ",maxlength )


    # Fill the text
    text_box.fill("Devika Nair")

    #get the input value from te inputbox
    enteredvalue=text_box.input_value()
    print('Value entered is : ',enteredvalue)
    page.wait_for_timeout(5000)

    # 2) Email Test Scenario
    text_email=page.locator("input#email")
    print('Email entered is : ',text_email)

    #visibility of element and enable or not
    expect(text_email).to_be_visible()
    expect(text_email).to_be_enabled()
    # check the attribute of the element
    expect(text_email).to_have_attribute("maxlength","25")

    #get maximum lenghth of attribute
    max_length=text_email.get_attribute("maxlength")
    print("Maximum length of Email: ",max_length )

    #fill the text
    text_email.fill("nayananairkl@gmail.com")

    #Entered value
    enteringvalue=text_email.input_value()
    print('Value entered is : ',enteringvalue)
    page.wait_for_timeout(5000)













