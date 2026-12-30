import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def base_url():
    return "https://demowebshop.tricentis.com/"

def test_comparisionofmethods(page:Page,base_url):
    page.goto(base_url)
    page.wait_for_timeout(3000)

    #get all images names
    products=page.locator(".product-title") # captured all the products
    print("products:",products)
    page.wait_for_timeout(5000)

    #Difference b/w inner_text() vs text_content
    print('products.nth(1):',products.nth(1))
    print('Using Inner text:=====>',products.nth(1).inner_text()) # return actual text
    print('Using Text Content:======>',products.nth(1).text_content()) # return content with special char and spaces

    #count the products
    count=products.count()
    print("count:",count)
    for i in range(count):
        print(products.nth(i).inner_text())

    # print()
    # for i in range(count):
    #     print(products.nth(i).text_content())

    # 2) all_inner_texts() vs all_text_contents()
    # print('All text contents:',products.all_text_contents())
    # print("All Inner texts:",products.all_inner_texts())
    #
    # products_names_trimmed=[pro.strip() for pro in products.all_text_contents()]
    # print('products_names_trimmed ',products_names_trimmed)


    #3) all()
    print('Using without all():',products)
    product_locators=products.all() # here split() products here
    print("product_locators:",product_locators)
    #get 1 product using indexing
    single_element=product_locators[0].inner_text()
    print("single_element:",single_element)
    for i in products.all():
        print(i.inner_text())










