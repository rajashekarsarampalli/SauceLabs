from playwright.sync_api import expect
from pages.cart import CartPage

def test_empty_cart_has_no_items(cart_page):
  expect(cart_page.page).to_have_url("https://www.saucedemo.com/cart.html")
  expect(cart_page.cart_items).to_have_count(0)
  expect(cart_page.cart_badge).to_be_hidden()

def test_cart_shows_added_items(inventory_page):
  inventory_page.add_to_cart("Sauce Labs Backpack")
  inventory_page.add_to_cart("Sauce Labs Bike Light")
  inventory_page.open_cart()
  cart = CartPage(inventory_page.page)
  expect(cart.cart_items).to_have_count(2)
  expect(cart.cart_badge).to_have_text("2")
  assert cart.get_item_names() == ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
  assert cart.get_item_prices() == [29.99, 9.99]

def test_remove_one_of_two_items(inventory_page):
  inventory_page.add_to_cart("Sauce Labs Backpack")
  inventory_page.add_to_cart("Sauce Labs Bike Light")
  inventory_page.open_cart()
  cart = CartPage(inventory_page.page)
  cart.remove_item("Sauce Labs Backpack")
  expect(cart.cart_items).to_have_count(1)
  expect(cart.cart_badge).to_have_text("1")
  assert cart.get_item_names() == ["Sauce Labs Bike Light"]

def test_removed_item_updates_inventory_button(inventory_page):
  inventory_page.add_to_cart("Sauce Labs Backpack")
  inventory_page.open_cart()
  cart = CartPage(inventory_page.page)
  cart.back_to_shopping()
  expect(cart.page).to_have_url("https://www.saucedemo.com/inventory.html")
  product = inventory_page.get_product("Sauce Labs Backpack")
  expect(product.get_by_role("button",name="Add to cart")).to_be_visible()

