from playwright.sync_api import Page, expect

from utils.ui_helpers import add_items_to_cart, build_checkout_user, click_and_log


def test_add_multiple_items_with_args_and_kwargs(log_page_storage: Page) -> None:
    # *args allows me pass 1, 2, or 6 product names seamlessly
    added = add_items_to_cart(
        log_page_storage,
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Onesie",
    )

    # **kwargs forwards Playwright's native timeout option straight to .click()
    click_and_log(
        log_page_storage.get_by_test_id("shopping-cart-link"),
        label="Shopping Cart Icon",
        timeout=5000
    )

    cart_names = log_page_storage.get_by_test_id("inventory-item-name").all_inner_texts()
    assert added == cart_names, f"Mismatch products at chopping cart, expected: {added}, got {cart_names}"


def test_checkout_requires_postal_code(log_page_storage: Page) -> None:
    add_items_to_cart(log_page_storage, "Sauce Labs Backpack")
    click_and_log(log_page_storage.get_by_test_id("shopping-cart-link"), label="Cart")
    click_and_log(log_page_storage.get_by_test_id("checkout"), label="Checkout", force=False)

    # Override only the single field under test
    user = build_checkout_user(postal_code="")
    log_page_storage.get_by_placeholder("First Name").fill(user["first_name"])
    log_page_storage.get_by_placeholder("Last Name").fill(user["last_name"])
    log_page_storage.get_by_placeholder("Zip/Postal Code").fill(user["postal_code"])
    click_and_log(log_page_storage.get_by_role("button",name="Continue"), label="Continue")

    expect(log_page_storage.get_by_role("alert")).to_have_text(
        "Error: Postal Code is required"
    )


    