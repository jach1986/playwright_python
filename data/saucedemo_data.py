# data/saucedemo_data.py
import pytest

INVALID_LOGIN_CASES = [
    pytest.param("", "secret_sauce", "Epic sadface: Username is required", id="usuario-vacio"),
    pytest.param("standard_user", "", "Epic sadface: Password is required", id="password-vacio"),
    pytest.param(
        "locked_out_user",
        "secret_sauce",
        "Epic sadface: Sorry, this user has been locked out",
        id="usuario-bloqueado",
    ),
    pytest.param(
        "standard_user",
        "clave_mala",
        "Epic sadface: Username and password do not match any user in this service",
        id="password-incorrecto",
    ),
]

PRODUCTS_TO_ADD = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Onesie",
]