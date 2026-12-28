import pytest
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page


@pytest.fixture(scope="session")
def base_url():
    return "https://testautomationpractice.blogspot.com/"

def test_single_select_dropdown(page:Page,base_url):
    page.goto(base_url)

    dropdown_options=page.locator('#colors>option')       #unsorted list
    #dropdown_options=page.locator('#animals>option')      #sortedlist

    #captured text values
    options_text=[text.strip() for text in dropdown_options.all_text_contents()]
    original_list=options_text.copy()
    sorted_list=sorted(original_list)

    print('original_list:',original_list)
    print('sorted_list:',sorted_list)

    if original_list==sorted_list:
        print('dropdown options are sorted order')
    else:
        print('dropdown options are not sorted order')



    list_of_phones=page.locator(".shelf-container>div>div>img").all_text_contents()
    print('list_of_phones:',list_of_phones)
    list_of_mobile_names=[text.strip() for text in list_of_phones]
    print('list_of_mobile_names:',list_of_mobile_names)


    page.wait_for_timeout(5000)