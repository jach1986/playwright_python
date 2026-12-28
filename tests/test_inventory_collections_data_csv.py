from pathlib import Path

from playwright.sync_api import Page, expect

from utils.data_loader import stream_products_csv


def test_ui_matches_streamed_csv_catalog(log_page_storage: Page) -> None:
    names = log_page_storage.get_by_test_id("inventory-item-name").all_inner_texts()
    row_prices = log_page_storage.get_by_test_id("inventory-item-price").all_inner_texts()
    ui_catalog = {
        name:float(row_price.replace("$", ""))
        for name, row_price in zip(names, row_prices, strict=True)
    }

    csv_path = Path("data/products.csv")
    checked_count= 0

    for expected in stream_products_csv(csv_path):
        product_name = expected["name"]
        assert product_name in ui_catalog, f"CSV product missing from UI: {product_name}"
        assert ui_catalog[product_name] == expected["price"], (
            f"Price mismatch for '{product_name}': "
            f"UI={ui_catalog[product_name]}, CSV={expected['price']}"
        )
        checked_count += 1

    assert checked_count > 0, "CSV generator yielded zero rows!"

