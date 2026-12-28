import re

from playwright.sync_api import Page, expect


# first test to evaluate the successful login
def test_successful_login(
    page: Page, standard_user: tuple[str, str]
) -> None:
    username, password = standard_user
    page.goto("/")
    # Gets locators and run actions on them
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()

# Assertions to validate if the login has been sucessful!    
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    #expect(page.get_by_title("Products")).to_have_text("Products")
    expect(page.get_by_text("Products")).to_be_visible()



def test_locked_out_user_cannot_login(
    page: Page, standard_user: tuple[str, str]
) -> None:
    _, password = standard_user
    page.goto("/")
    # Gets locators and run actions on them
    page.get_by_placeholder("Username").fill("locked_out")
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()

    # Assertions to validate that hte only registered user can log in
    error_banner_v1 = page.get_by_role("alert")    
    expect(error_banner_v1).to_be_visible()
    expect(error_banner_v1).to_have_text("Epic sadface: Username and password do not match any user in this service")


def test_empty_credentials_show_validation_error(page: Page) -> None:
    page.goto("/")
    # Gets locators and run actions on them  
    page.get_by_role("button", name="Login").click()

    # Assertions to validate the error message
    error_banner_v1 = page.get_by_role("alert")    
    expect(error_banner_v1).to_be_visible()
    expect(error_banner_v1).to_have_text("Epic sadface: Username is required")











