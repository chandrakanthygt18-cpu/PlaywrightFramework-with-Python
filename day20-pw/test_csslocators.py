import pytest
from playwright.sync_api import Page,expect

''' 
tag & id                            tag#id
tag & class 
tag & attriute
tag class and attribute

'''
def test_verify_css_locators(page:Page):
    page.goto("https://demowebshop.tricentis.com/")

    # 1) tag & id
    # tag is optional in every combination

    page.locator("input#small-searchterms").fill("T-Shirts")
    page.locator("#small-searchterms").fill("T-Shirts")
    page.wait_for_timeout(5000)

    # 2) tag & class combinations ,divided with .

    page.locator("input.ui-autocomplete-input").fill("T-Shirts") #should not be space in b/w value
    page.locator(".search-box-text").fill("T-Shirts")
    page.wait_for_timeout(5000)

    # 3)tag & attribute

    page.locator("input[name=q]").fill("T-Shirts")
    page.locator("[name=q]").fill("T-Shirts")
    page.wait_for_timeout(5000)


    # 4)tag class & attribute
    page.locator("input.search-box-text[name=q]").fill("T-shirts")
    page.locator(".search-box-text[value='Search store']").fill("T-shirts")
    page.wait_for_timeout(5000)





