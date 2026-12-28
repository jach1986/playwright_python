import re

from playwright.sync_api import Page, expect




def login_as(page: Page, credentials: tuple[str, str]) -> None:
    username, password = credentials
    page.goto("/")
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(page.get_by_text("Products")).to_be_visible()


def test_products_sort_low_to_hihg_using_list(page: Page, standard_user: tuple[str, str]) -> None:
    login_as(page, standard_user)

    page.get_by_role("combobox", name="Sort products").select_option("lohi")

    # get the all prices after sorting
    raw_prices: list[str] = page.get_by_test_id("inventory-item-price").all_inner_texts() 
    # convert str to float
    prices: list[float] = []
    # Loads prices as float without "$"
    for raw_price in raw_prices:
        prices.append(float(raw_price.replace("$", "")))

    # Compare UI order against Python's sorted() copy
    assert prices == sorted(prices), f"Prices not sorted ascending: {prices}"    

    # Slicing: confirm cheapest item is under $10 and most expensive is over $40
    assert prices[0] < 10.0, f"Unexpected lowest price: {prices[0]}"
    assert prices[-1] > 40.0, f"Unexpected highest price: {prices[-1]}"


def test_catalog_has_no_duplicted_and_matches_expected_set(page: Page, standard_user: tuple[str, str]) -> None:
    login_as(page, standard_user)

    ui_names: list[str] = page.get_by_test_id("inventory-item-name").all_inner_texts()
    unique_names: set[str] = set(ui_names)

    # 1. Duplicate check: if a set is shorter than the list, duplicates exist
    assert len(ui_names) == len(unique_names), f"Duplicate products found in: {ui_names}"    

    # 2. Set difference: instantly shows what is missing or unexpected
    expected_featured: set[str] = {
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light",
        "Sauce Labs Onesie",
    }

    missing = expected_featured - unique_names
    assert not missing, f"Missing expected products from UI: {missing}"


def test_product_prices_match_expected_dict(page: Page, standard_user: tuple[str, str]) -> None:
    login_as(page, standard_user)

    cards = page.get_by_test_id("inventory-item")
    catalog: dict[str, float] = {}

    for i in range(cards.count()):
        card = cards.nth(i)
        name = card.get_by_test_id("inventory-item-name").inner_text()
        price_text = card.get_by_test_id("inventory-item-price").inner_text()
        catalog[name] = float(price_text.replace("$", ""))
    print(f"The complete catalog: {catalog}")    

    expected_prices: dict[str, float] = {
        "Sauce Labs Backpack": 29.99,
        "Sauce Labs Bike Light": 9.99,
        "Sauce Labs Fleece Jacket": 49.99,
    }

    for product, expected_price in expected_prices.items():
        actual_price = catalog.get(product)
        assert actual_price is not None, f"Product '{product}' not found in UI catalog"
        assert actual_price == expected_price, (
            f"Price mismatch for '{product}': expected {expected_price}, got {actual_price}"
        )