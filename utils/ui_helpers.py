import functools
from typing import Any

from playwright.sync_api import Locator, Page, expect


def click_and_log(locator: Locator, label: str, **kwargs: Any) -> None:
    """Click a locator, log the action, and forward any Playwright click() options."""
    print(f"[QA Action] Clicking: {label} (options={kwargs})")
    locator.click(**kwargs)


def add_items_to_cart(page: Page, *item_names: str, verify_badge: bool = True) -> list[str]:
    """Add any number of SauceDemo products to the cart using *args."""
    if not item_names:
        raise ValueError("Provide at least one product name to add to the cart.")

    added: list[str] = []
    for name in item_names:
        card = page.get_by_test_id("inventory-item").filter(has_text=name)
        card.get_by_role("button", name="Add to cart").click()
        added.append(name)

    if verify_badge:
        expect(page.get_by_test_id("shopping-cart-badge")).to_have_text(str(len(added)))    

    return added

def add_items_to_cart_decorator(*item_names: str, verify_badge: bool = True):
    """Add any number of SauceDemo products to the cart using *args."""
    if not item_names:
        raise ValueError("Provide at least one product name to add to the cart.")

    def decorator(test_func):
        """Receives the function to decor."""

        @functools.wraps(test_func)
        def wrapper(log_page_storage, *args, **kwargs):
            """Adds products and then runs the test"""
            added = []
            for name in item_names:
                card = log_page_storage.get_by_test_id("inventory-item").filter(has_text=name)
                card.get_by_role("button", name="Add to cart").click()
                added.append(name)
            
            if verify_badge:
                expect(log_page_storage.get_by_test_id("shopping-cart-badge")).to_have_text(str(len(added)))
            return test_func(log_page_storage, *args, **kwargs) 
        return wrapper
    return decorator   
                  




def build_checkout_user(**overrides: str) -> dict[str, str]:
    """Return a valid checkout payload with optional field overrides for negative tests."""
    defaults = {
        "first_name": "Andres",
        "last_name": "QA",
        "postal_code": "250037",
    }
    unknown_keys = set(overrides) - set(defaults) # check if field(s) sent by override exists in defaults
    if unknown_keys:
        raise ValueError(f"Unknown checkout user fields: {unknown_keys}")

    return {**defaults, **overrides}





