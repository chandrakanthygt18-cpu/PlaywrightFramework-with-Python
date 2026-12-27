from operator import index

import pytest
from playwright.sync_api import Page, expect


@pytest.fixture(scope="session")
def base_url():
    return "https://testautomationpractice.blogspot.com/"

def test_checkboxs(page:Page,base_url):
    page.goto(base_url)

    # Multiple Operations from Check boxes
    # 1) Select Specific checkbox (Sunday)
    # sunday_checkbox=page.get_by_label("Sunday")
    # sunday_checkbox.check()
    # expect(sunday_checkbox).to_be_checked()
    # page.wait_for_timeout(5000)
    #
    # #2)checkbox (monday)
    # monday_checkbox=page.get_by_label("Monday")
    # monday_checkbox.check()
    # expect(monday_checkbox).to_be_checked()
    # page.wait_for_timeout(5000)
    #
    # #)checkbox(Tuesday)
    # tuesday_checkbox=page.get_by_label("Tuesday")
    # tuesday_checkbox.check()
    # expect(tuesday_checkbox).to_be_checked()
    # page.wait_for_timeout(5000)
    #
    # #checkbox wednesday
    # wednesday_checkbox=page.get_by_label("Wednesday")
    # wednesday_checkbox.check()
    # expect(wednesday_checkbox).to_be_checked()
    # page.wait_for_timeout(5000)
    #
    # #checkbox thursday
    # thursday_checkbox=page.get_by_label("Thursday")
    # thursday_checkbox.check()
    # expect(thursday_checkbox).to_be_checked()
    # page.wait_for_timeout(5000)
    #
    # #checkbox Friday
    # friday_checkbox=page.get_by_label("Friday")
    # friday_checkbox.check()
    # expect(friday_checkbox).to_be_checked()
    # page.wait_for_timeout(5000)
    #
    # #Checkbox Saturday
    # saturday_checkbox=page.get_by_label("Saturday")
    # saturday_checkbox.check()
    # expect(saturday_checkbox).to_be_checked()
    # page.wait_for_timeout(5000)

    #### Count number of checkboxes
    days=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']

    checkboxes=[page.get_by_label(day) for day in days]
    print('Checkboxes ',checkboxes)
    print('Length od checkboxes ',len(checkboxes))
    # for day in days:
    #     checkbox=page.get_by_label(day)
    #     checkboxes.append(checkbox)
    # print('Checkboxes : ',checkboxes)

    # select all the checkboxes and assert each check box is selected
    # for checkbox in checkboxes:
    #     checkbox.check()
    #     expect(checkbox).to_be_checked()
    # page.wait_for_timeout(10000)

    #last 3 check boxes
    # for checkbox in checkboxes:
    #     checkbox.check()
    #     expect(checkbox).to_be_checked()
    # page.wait_for_timeout(5000)
    #
    # #last 3 uncheckboxes
    # for  checkbox in checkboxes[-3:]:
    #     checkbox.uncheck()
    #     expect(checkbox).not_to_be_checked()
    #
    # page.wait_for_timeout(5000)
    #
    # #5 toggle checkboxes
    # for checkbox in checkboxes:
    #     if checkbox.is_checked():
    #         checkbox.uncheck()
    #         expect(checkbox).not_to_be_checked()
    #     else:
    #         checkbox.check()
    #         expect(checkbox).to_be_checked()
    # page.wait_for_timeout(5000)


    #Randomly checkboxes
    # indexes=[1,3,6]
    # for i in indexes:
    #     checkboxes[i].check()
    #     expect(checkboxes[i]).to_be_checked()
    # page.wait_for_timeout(5000)

    # select checkbox based on the label /input value

    weekday='Friday'
    for label in days:
        if label==weekday:
            checkbox=page.get_by_label(label)
            checkbox.check()
            expect(checkbox).to_be_checked()
    page.wait_for_timeout(5000)














