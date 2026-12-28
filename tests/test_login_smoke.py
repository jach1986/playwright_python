import re

from playwright.sync_api import Page, expect


def test_login_exitoso_redirige_a_inventario(
    page: Page, standard_user: tuple[str, str]
) -> None:
    username, password = standard_user
    page.goto("/")

    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()

    expect(page).to_have_url(re.compile(r".*/inventory\.html"))
    expect(page.get_by_text("Products")).to_be_visible()


def test_login_usuario_bloqueado_muestra_error(
    page: Page, standard_user: tuple[str, str]
) -> None:
    _, password = standard_user
    page.goto("/")

    page.get_by_placeholder("Username").fill("locked_out_user")
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()

    error_banner = page.locator('[data-test="error"]')
    expect(error_banner).to_be_visible()
    expect(error_banner).to_contain_text("Sorry, this user has been locked out.")
    expect(page).to_have_url("/")


def test_login_campos_vacios_prioriza_error_de_usuario(page: Page) -> None:
    page.goto("/")

    page.get_by_role("button", name="Login").click()

    error_banner = page.locator('[data-test="error"]')
    expect(error_banner).to_be_visible()
    expect(error_banner).to_have_text("Epic sadface: Username is required")
