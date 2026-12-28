import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def base_url():
    return "https://testautomationpractice.blogspot.com/"

def test_single_select_dropdown(page:Page,base_url):
    page.goto(base_url)

    #select multiple options fro the dropdowns by using
    # 3ways
    # 1)by using labels   -->multiple lables
    # 2)by using value of attribute -->multiple labels
    # 3)by using index   -->multiple indexes

    # get the element
    # using labels
    #page.locator("#colors").select_option(["Red","Blue","Green"]) # these all are labels
    #page.locator('#colors').select_option(label=["Red","Blue","Green"])  # using by label


    # By Using Values with multiple selector
    #page.locator("#colors").select_option(['red','blue','green','yellow'])
    #page.locator("#colors").select_option(value=['red','blue','green','yellow'])


    ## By Using indexes with multiple selector

    # page.locator('#colors').select_option(index=[1,3,5,6])
    # page.wait_for_timeout(5000)

    #all_multiple_elements=page.locator('#colors>option').all_text_contents()
    # color_multiple_dropdown_elements=[ele.strip() for ele in page.locator('#colors>option').all_text_contents()]
    # print('color_multiple_dropdown_elements:',color_multiple_dropdown_elements)
    # for color in color_multiple_dropdown_elements:
    #     print(color)

    drop_down_options=page.locator('#colors>option')
    expect(drop_down_options).to_have_count(7)








