from playwright.sync_api import Page,expect

def test_verifyPageUrl(page:Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm;jsessionid=7A163A0DEF82797230B77E1AC615562F")

    myUrl=page.url
    print('Url of Application',myUrl)
    expect(page).to_have_url("https://parabank.parasoft.com/parabank/index.htm;jsessionid=7A163A0DEF82797230B77E1AC615562F")


# Title Valiation

def test_verifyTitleUrl(page:Page):
    page.goto("https://parabank.parasoft.com/parabank/index.htm;jsessionid=7A163A0DEF82797230B77E1AC615562F")
    myTitle=page.title
    print('Title of Page',myTitle)
    expect(page).to_have_title("ParaBank | Welcome | Online Banking")