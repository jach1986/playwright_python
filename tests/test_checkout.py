# tests/test_e2e_checkout.py
from playwright.sync_api import expect

from utils.ui_helpers import add_items_to_cart_decorator


@add_items_to_cart_decorator("Sauce Labs Backpack", "Sauce Labs Bike Light")
def test_e2e_checkout_two_products(log_page_storage):
    # the decorator already added 2 products; here only runs the checkout
    log_page_storage.get_by_test_id("shopping-cart-link").click()
    log_page_storage.get_by_test_id("checkout").click()

    log_page_storage.get_by_test_id("firstName").fill("Andres")
    log_page_storage.get_by_test_id("lastName").fill("Cruz")
    log_page_storage.get_by_test_id("postalCode").fill("250030")
    log_page_storage.get_by_test_id("continue").click()

    log_page_storage.get_by_test_id("finish").click()
    expect(log_page_storage.get_by_test_id("complete-header")).to_have_text(
        "Thank you for your order!"
    )


@add_items_to_cart_decorator("Sauce Labs Onesie", verify_badge=False)
def test_e2e_checkout_one_product(log_page_storage):
    # Mismo decorador, distinto producto y sin validar el badge
    log_page_storage.get_by_test_id("shopping-cart-link").click()
    expect(log_page_storage.get_by_test_id("title")).to_have_text("Your Cart")
    expect(log_page_storage.get_by_test_id("inventory-item-name")).to_have_text(
        "Sauce Labs Onesie"
    )