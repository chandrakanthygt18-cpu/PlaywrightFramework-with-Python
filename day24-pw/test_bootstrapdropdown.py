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


    # Click on PIM Tag
    page.get_by_text("PIM").click()
    page.wait_for_timeout(1000)

    # click on the job title dropdown
    page.locator("form i").nth(2).click() # this will open the options
    page.wait_for_timeout(1000)

    #capture all those options from dropdown of bootstrap
    options=page.locator("div[role='listbox'] span")
    print("Orange Orm Options:",options)

    #count no of options
    option_count=options.count()
    print("option_count:",option_count)
    expect(options).to_have_count(option_count)

    #print all options
    print('print_all_options:',options.all_text_contents())
    list_of_options=[option.strip() for option in options.all_text_contents()]
    print("list_of_options:",list_of_options)
    for option in list_of_options:
        print(option)
    print('Length of options:',len(list_of_options))
    # page.wait_for_timeout(5000)

    for i in range(option_count):
        print(options.nth(i).text_content())
    #
    #select /click on specific option
    for ele in range(option_count):
        text=options.nth(ele).inner_text()
        if text=='Finance Manager':
            options.nth(ele).click()
            break

    page.wait_for_timeout(10000)






    # page.goto("https://mdbootstrap.com/docs/standard/extended/dropdown-multilevel/?utm_source=chatgpt.com")
    # page.locator("button.dropdown-toggle[id='dropdownMenuButton']").nth(0).click()
    # dropdown_option=page.locator("ul.dropdown-menu[data-popper-placement='bottom-start'] a")
    # print("dropdown_option:",dropdown_option)
    # count_of_MDB=dropdown_option.count()
    # print("count_of_MDB:",count_of_MDB)
    # expect(dropdown_option).to_have_count(count_of_MDB)
    # page.wait_for_timeout(5000)












    # #click on PIM
    # page.get_by_text("PIM").click()
    # page.wait_for_timeout(1000)
    #
    # #click on the job titleDropdown
    # page.locator("form i").nth(2).click()#this will open the actions
    # page.wait_for_timeout(1000)
    #
    #
    # # another example of bootstrap here
    # page.goto("https://www.w3schools.com/bootstrap5/bootstrap_dropdowns.php?utm_source=chatgpt.com")
    # #page.locator("button[class='btn btn-primary dropdown-toggle']").nth(0).click()
    # page.wait_for_timeout(1000)
    # page.locator("button[class='btn btn-primary dropdown-toggle']").nth(-1).click()
    # page.locator("button[class='btn btn-primary dropdown-toggle']").select_option("")
    # page.wait_for_timeout(10000)




