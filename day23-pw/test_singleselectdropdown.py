import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def base_url():
    return "https://testautomationpractice.blogspot.com/"

def test_single_select_dropdown(page:Page,base_url):
    page.goto(base_url)


    #3 ways to select option from the dropdown
    #using Label
    #---------------------
    #page.locator("#country").select_option(label='United Kingdom')
    #page.locator('#country').select_option(label='India')
    # page.locator('#country').select_option('France')
    # page.locator('#country').select_option('Germany')
    # page.locator('#country').select_option('Australia')
    # page.locator('#country').select_option('Japan')
    #page.locator('#country').select_option('Brazil')


    # by using Attribute value
    # page.locator('#country').select_option('germany')
    # page.locator('#country').select_option('france')
    # page.locator('#country').select_option('japan')
    #page.locator('#country').select_option(value='usa')

    # by using index
    # page.locator('#country').select_option(index=0)
    # page.locator('#country').select_option(index=1)
    # page.locator('#country').select_option(index=2)
    # page.locator('#country').select_option(index=3)
    #page.locator('#country').select_option(index=4)

    #check Number of options in dropdown
    dropdown_options=page.locator('#country>option')
    expect(dropdown_options).to_have_count(10)
    print('dropdown_options:',dropdown_options)

    #list collections
    print('list collections:',dropdown_options.all_text_contents())
    # for drop in dropdown_options.all_text_contents():
    #     print(drop.strip())

    #Note
    #dropdown_options=page.locator('#country>option')
    #dropdown_options.all_text_contents()  -->it will return list collections and read each and every test

    #using List Comprehensive
    options_text=[drop.strip()for drop in dropdown_options.all_text_contents()]
    print('options_text:',options_text)
    for option in options_text:
        print(option)






