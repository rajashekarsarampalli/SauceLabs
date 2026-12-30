import re
import pytest
from playwright.sync_api import expect
from pages.users import Auth
from pages.inventory import InventoryPage

NAMES = [
    "Sauce Labs Backpack",
    "Sauce Labs Bike Light",
    "Sauce Labs Bolt T-Shirt",
    "Sauce Labs Fleece Jacket",
    "Sauce Labs Onesie",
]

USERS = [
    "standard_user",
    pytest.param(
        "problem_user",
        marks=pytest.mark.xfail(reason="Known problem_user UI bug"),
    ),
]


def test_add_multiple_items_updates_cart_badge(inventory):
    for name in NAMES:
        inventory.add_to_cart(name)
    expect(inventory.cart_badge).to_have_text(str(len(NAMES)))


def test_remove_visibility(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    expect(inventory.cart_badge).to_have_text("1")
    product = inventory.get_product("Sauce Labs Backpack")
    expect(product.get_by_role("button", name="Remove")).to_be_visible()


@pytest.mark.parametrize(
    "order,reverse",
    [
        ("az", False),
        ("za", True),
    ],
)
def test_sorting_by_name(inventory, order, reverse):
    inventory.sort_by(order)
    products = inventory.get_all_product_names()
    assert products == sorted(products, reverse=reverse)


@pytest.mark.parametrize(
    "order,reverse",
    [
        ("lohi", False),
        ("hilo", True),
    ],
)
def test_sort_by_price(inventory, order, reverse):
    inventory.sort_by(order)
    prices = inventory.get_all_product_prices()
    assert prices == sorted(prices, reverse=reverse)


def test_open_product_details(inventory):
    inventory.open_product("Sauce Labs Backpack")
    expect(inventory.page).to_have_url(re.compile(r".*/inventory-item\.html\?id=\d+"))
    expect(inventory.page.locator('[data-test="inventory-item-name"]')).to_have_text("Sauce Labs Backpack")
    expect(inventory.page.locator('[data-test="inventory-item-price"]')).to_have_text("$29.99")


def test_open_cart_shows_added_item(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()
    expect(inventory.page).to_have_url("https://www.saucedemo.com/cart.html")
    expect(inventory.page.locator('[data-test="inventory-item-name"]')).to_have_text("Sauce Labs Backpack")


def test_cart_persists_on_reload(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.page.reload()
    expect(inventory.cart_badge).to_have_text("1")


def test_reset_app_state_clears_cart(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    expect(inventory.cart_badge).to_have_text("1")
    inventory.reset_app_state()
    expect(inventory.cart_badge).to_be_hidden()


def test_logout_redirects_to_login_page(inventory):
    inventory.logout()
    expect(inventory.page).to_have_url("https://www.saucedemo.com/")


# --- Tests comparing standard_user vs problem_user (known bugs marked xfail) ---

@pytest.mark.parametrize("username", USERS)
def test_product_images_are_unique(page, username):
    page.goto("https://www.saucedemo.com/")
    Auth(page).login(username, "secret_sauce")
    inventory = InventoryPage(page)

    imgs = inventory.page.locator(".inventory_item_img img")
    srcs = imgs.evaluate_all("els => els.map(e => e.getAttribute('src'))")
    assert len(srcs) == len(set(srcs)), f"Duplicate images for {username}: {srcs}"


@pytest.mark.parametrize("username", USERS)
def test_remove_item_updates_cart(page, username):
    page.goto("https://www.saucedemo.com/")
    Auth(page).login(username, "secret_sauce")
    inventory = InventoryPage(page)

    product_name = "Sauce Labs Backpack"
    inventory.add_to_cart(product_name)
    inventory.remove_from_cart(product_name)

    expect(inventory.cart_badge).to_be_hidden()
    product = inventory.get_product(product_name)
    expect(product.get_by_role("button", name="Add to cart")).to_be_visible()


@pytest.mark.parametrize("username", USERS)
def test_sort_price_low_to_high(page, username):
    page.goto("https://www.saucedemo.com/")
    Auth(page).login(username, "secret_sauce")
    inventory = InventoryPage(page)

    inventory.sort_by("lohi")
    prices = inventory.get_all_product_prices()
    assert prices == sorted(prices)