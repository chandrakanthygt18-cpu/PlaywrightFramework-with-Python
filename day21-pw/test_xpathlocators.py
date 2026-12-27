import pytest
from playwright.sync_api import Page,expect


def test_xpath_locators(page:Page):
    page.goto("https://demowebshop.tricentis.com/")
    page.wait_for_timeout(5000)

    # how to use absolute xpath(full xpath)
    # 1) abosulute xpath(full xpath)
    logo=page.locator("//html/body/div[4]/div[1]/div[1]/div[1]/a/img")
    expect(logo).to_be_visible()

    # 2)Relative xpath   //tagname[@attribute='value']
    expect(page.locator("//img[@alt='Tricentis Demo Web Shop']")).to_be_visible()
    expect(page.locator("//img[@alt='Picture of 14.1-inch Laptop']")).to_be_visible()

    # Xpath functions
    # 3) Xpath with contains()
    products=page.locator("//h2//a[contains(@href,'computer')]")

    expect(products).to_have_count(products.count())


    print("First computer product",products.first.text_content())  #first computer product
    print("Last computer product",products.last.text_content())    #Last computer Product
    print("N-th computer Product:",products.nth(3).text_content())  # nth computer product


    #loops
    Product_titles=products.all_text_contents()
    print("Product titles:",Product_titles)
    for i in Product_titles:
        print(i)


    building_products=page.locator("//h2//a[starts-with(@href,'/build')]")
    print("Building products:",building_products.count())
    expect(building_products).to_have_count(building_products.count())

    # x path with text() - is representing inner text of the element
    # text method is representing the inner text
    #<input text="xyz">
    #<input name="abc">welcome </input> -- here welcome is inner text
    registration_link=page.locator("//a[text()='Register']")
    expect(registration_link).to_be_visible()

    #xpath with last()
    googlepluslink=page.locator("//div[@class='column follow-us']//li[last()]")
    expect(googlepluslink).to_have_text("Google+")

    #xpath with position
    twitterlink = page.locator("//div[@class='column follow-us']//li[position()=2]")
    expect(twitterlink).to_have_text("Twitter")












