import pytest
from playwright.sync_api import expect

from data.saucedemo_data import INVALID_LOGIN_CASES
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.data_loader import load_invalid_login_cases


@pytest.mark.parametrize("username, password, expected_error", INVALID_LOGIN_CASES)
def test_login_negative_scenarios(page, username, password, expected_error):
    login_page = LoginPage(page)

    login_page.open().login(username, password)

    expect(login_page.error_banner).to_be_visible()
    expect(login_page.error_banner).to_contain_text(expected_error)

@pytest.mark.parametrize("username, password, expected_error", load_invalid_login_cases())
def test_login_negative_scenarios_json(page, username, password, expected_error):
    login_page = LoginPage(page)

    login_page.open().login(username, password)

    expect(login_page.error_banner).to_be_visible()
    expect(login_page.error_banner).to_contain_text(expected_error)

def test_login_successful_add_items(page):
    login_page = LoginPage.start(page)
    inventory_page = InventoryPage.start(page)

    # Step 1: goto saucedemo.com and then fill up user and password
    # login_page.open().login("standard_user", "secret_sauce")
    login_page.login("standard_user", "secret_sauce")

    expect(inventory_page.title).to_have_text("Products")

    inventory_page.add_item("Sauce Labs Backpack").add_item("Sauce Labs Bike Light")
    expect(inventory_page.cart_badge).to_have_text("2")

def test_locked_out_user_error_banner(page):
    login_page = LoginPage.start(page)

    login_page.login("locked_out_user", "secret_sauce")
    expect(login_page.error_banner).to_be_visible()
    expect(login_page.error_banner).to_have_text("Epic sadface: Sorry, this user has been locked out.")

def test_sorts_products_by_price(log_page_storage):
    # Aquí reutilizas tu fixture log_page_storage directamente con InventoryPage
    inventory_page = InventoryPage.start(log_page_storage)

    inventory_page.sort_by("lohi")
    prices = inventory_page.get_prices()

    assert prices == sorted(prices), f"Prices don't sorted properly: {prices}"






