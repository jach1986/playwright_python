import re

from playwright.sync_api import Page, expect


def test_products_sort_low_to_high_using_comprehension(log_page_storage: Page) -> None:    

    log_page_storage.get_by_role("combobox", name="Sort products").select_option("lohi")

    # get the all prices after sorting
    raw_prices: list[str] = log_page_storage.get_by_test_id("inventory-item-price").all_inner_texts() 
    # convert str to float using a comprehension    
    prices: list[float] = [(float(raw_price.replace("$", "")))for raw_price in raw_prices]
    print(f"The prices catched: {prices}") 

    # Filtered comprehension: isolate budget items under $20
    budget_prices = [price for price in prices if price < 20.0]
    print (f"the bugget under 20 bucks is: {budget_prices}") 

    assert prices == sorted(prices), f"Prices not sorted ascending: {prices}" 
    assert len(budget_prices) == 4, f"Expected 4 items under $20, got {budget_prices}"  


def test_product_prices_match_expected_dict_comprehension(log_page_storage: Page) -> None:
    
    names = log_page_storage.get_by_test_id("inventory-item-name").all_inner_texts()
    raw_prices = log_page_storage.get_by_test_id("inventory-item-price").all_inner_texts() 

    # Comprehension to create a catalog variable with current DOM products and prices [type float]
    catalog: dict[str, float] = {
        name: float(price.replace("$",""))
        for name, price in zip (names, raw_prices, strict=True)
    }
    print(f"The catalog processed: {catalog}")

    # 2. Set difference: instantly shows what is missing or unexpected
    expected_prices: dict[str, float] = {
        "Sauce Labs Backpack": 29.99,
        "Sauce Labs Bike Light": 9.99,
        "Sauce Labs Onesie": 7.99,
    }

    for product, expected_price in expected_prices.items():
        actual_price = catalog.get(product)
        assert actual_price == expected_price, (
            f"Mismatch for '{product}': expected {expected_price}, got {actual_price}"
        )
        


def test_product_prices_match_expected_dict(log_page_storage: Page) -> None:
    
    cards = log_page_storage.get_by_test_id("inventory-item")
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